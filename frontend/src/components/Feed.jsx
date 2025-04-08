import React, { useState, useEffect } from "react";
import { Box, Typography, Button, TextField, Paper, LinearProgress } from "@mui/material";
import Layout from "./Layout";

const delay = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

function Feed() {
    const [inputPath, setInputPath] = useState("");
    const [outputPath, setOutputPath] = useState("");
    const [inputFileCount, setInputFileCount] = useState(0);
    const [outputFileCount, setOutputFileCount] = useState(0);
    const [progress, setProgress] = useState([]);
    const [loading, setLoading] = useState(false);
    const [progressValue, setProgressValue] = useState(0);

    useEffect(() => {
        if (inputPath) fetchFileCount(inputPath, setInputFileCount);
        if (outputPath) fetchFileCount(outputPath, setOutputFileCount);
    }, [inputPath, outputPath]);

    const fetchFileCount = async (folderPath, setFileCount) => {
        if (!folderPath) return;
        try {
            console.log(`🔍 Fetching file count for: ${folderPath}`);
            const response = await fetch("http://127.0.0.1:5001/count_files", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ folder_path: folderPath }),
            });

            const data = await response.json();
            console.log(`📂 File count response: ${JSON.stringify(data)}`);
            setFileCount(data.file_count || 0);
        } catch (error) {
            console.error("⚠️ Error fetching file count:", error);
        }
    };

    const handleFolderBrowse = async (setPath, setFileCount) => {
        try {
            const input = document.createElement("input");
            input.type = "file";
            input.webkitdirectory = true;
            input.addEventListener("change", (event) => {
                if (event.target.files.length > 0) {
                    const file = event.target.files[0];
                    const folderPath = file.webkitRelativePath
                        ? file.webkitRelativePath.substring(0, file.webkitRelativePath.lastIndexOf("/"))
                        : ""; // Get the directory part of the file path
                    
                    // If webkitRelativePath is available, we simulate full path behavior
                    const fullFolderPath = "/Users/Margot/Desktop/" + folderPath; // You can customize this for your system
                    console.log("📂 Selected Folder:", fullFolderPath);
    
                    setPath(fullFolderPath);
                    fetchFileCount(fullFolderPath, setFileCount);
                } else {
                    console.error("⚠️ ERROR: Folder path is undefined.");
                }
            });
            input.click();
        } catch (error) {
            console.error("⚠️ Folder selection aborted:", error);
        }
    };    

    const runPipeline = async (pipeline) => {
        if (!inputPath || !outputPath) {
            setProgress(["❌ Please select both input and output folders."]);
            return;
        }
    
        setProgress(["🚀 Starting pipeline..."]);
        setLoading(true);
        setProgressValue(0);
    
        console.log(`🚀 Sending Pipeline: ${pipeline}`);
    
        try {
            const response = await fetch("http://127.0.0.1:5001/run_pipeline", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({
                    input_dir: inputPath,
                    output_dir: outputPath,
                    pipeline: pipeline
                }),
            });
    
            const reader = response.body.getReader();
            const decoder = new TextDecoder("utf-8");
    
            let text = "";
            while (true) {
                const { done, value } = await reader.read();
                if (done) break;
    
                text += decoder.decode(value);
                const steps = text.split("☞").filter(step => step.trim() !== "");
    
                // Loop through each step and update state one by one
                for (const step of steps) {
                    setProgress((prev) => [...prev, `☞ ${step.trim()}`]);
                    await delay(1000);  // 1-second delay between steps
                }
    
                // Update the progress percentage
                const match = text.match(/\((\d+)%\)/);
                if (match) {
                    const percentage = parseInt(match[1]);
                    setProgressValue(percentage);
                }
            }
    
            setProgress((prev) => [...prev, "✅ Pipeline completed successfully!"]);
        } catch (error) {
            console.error("Error running pipeline:", error);
            setProgress((prev) => [...prev, "❌ Pipeline failed!"]);
        }
    
        setLoading(false);
    };

    return (
        <Layout>
            <Box display="flex">
                <Box flex={1} display="flex" justifyContent="center" alignItems="center">
                    <Paper sx={{ padding: "30px", backgroundColor: "white", width: "60%", borderRadius: "10px", boxShadow: "4px 4px 15px rgba(0,0,0,0.15)", textAlign: "center" }}>
                        
                        <Box sx={{ marginTop: "20px" }}>
                            <Typography sx={{ fontSize: "1.2rem", fontWeight: "bold", marginBottom: "10px" }}>
                                📂 Input Folder Path
                            </Typography>
                            <TextField 
                                fullWidth 
                                value={inputPath} 
                                onChange={(e) => {
                                    setInputPath(e.target.value);
                                    fetchFileCount(e.target.value, setInputFileCount);
                                }} 
                                placeholder="Paste input folder path here"
                                sx={{ marginBottom: "15px" }} 
                            />
                            <Button 
                                variant="contained" 
                                onClick={() => handleFolderBrowse(setInputPath, setInputFileCount)} 
                                sx={{ marginBottom: "10px", backgroundColor: "#7da30b", color: "white" }}
                            >
                                Browse
                            </Button>
                            {inputPath && <Typography sx={{ fontSize: "0.9rem", color: "gray" }}>✅ Selected: {inputPath} ({inputFileCount} files)</Typography>}

                            <Typography sx={{ marginTop: "20px", fontSize: "1.2rem", fontWeight: "bold", marginBottom: "10px" }}>
                                📁 Output Folder Path
                            </Typography>
                            <TextField 
                                fullWidth 
                                value={outputPath} 
                                onChange={(e) => {
                                    setOutputPath(e.target.value);
                                    fetchFileCount(e.target.value, setOutputFileCount);
                                }} 
                                placeholder="Paste output folder path here"
                                sx={{ marginBottom: "15px" }} 
                            />
                            <Button 
                                variant="contained" 
                                onClick={() => handleFolderBrowse(setOutputPath, setOutputFileCount)} 
                                sx={{ marginBottom: "10px", backgroundColor: "#7da30b", color: "white" }}
                            >
                                Browse
                            </Button>
                            {outputPath && <Typography sx={{ fontSize: "0.9rem", color: "gray" }}>✅ Selected: {outputPath} ({outputFileCount} files)</Typography>}
                        </Box>

                        <Box sx={{ marginTop: "20px" }}>
                            <Button 
                                variant="contained" 
                                onClick={() => runPipeline(1)} 
                                sx={{ 
                                    marginRight: "10px", 
                                    fontSize: "0.9rem", 
                                    padding: "10px 20px", 
                                    backgroundColor: "#6a0dad", 
                                    color: "white",
                                    "&:hover": { backgroundColor: "#5a0ca3" }
                                }}
                            >
                                Run Pipeline 1
                            </Button>
                            <Button 
                                variant="contained" 
                                onClick={() => runPipeline(2)}
                                sx={{ 
                                    fontSize: "0.9rem", 
                                    padding: "10px 20px", 
                                    backgroundColor: "#ff9800", 
                                    color: "white",
                                    "&:hover": { backgroundColor: "#e68900" }
                                }}
                            >
                                Run Pipeline 2
                            </Button>
                        </Box>

                        {loading && (
                            <Box sx={{ marginTop: "20px" }}>
                                <Typography sx={{ fontSize: "1rem", fontWeight: "bold" }}>
                                    Processing...
                                </Typography>
                                <LinearProgress variant="determinate" value={progressValue} sx={{ marginTop: "5px" }} />
                            </Box>
                        )}

                        <Box sx={{ marginTop: "20px", textAlign: "left" }}>
                            {progress.map((msg, index) => (
                                <Typography key={index} sx={{ fontSize: "1rem", color: "black" }}>
                                    {msg}
                                </Typography>
                            ))}
                        </Box>
                    </Paper>
                </Box>
            </Box>
        </Layout>
    );
}

export default Feed;
