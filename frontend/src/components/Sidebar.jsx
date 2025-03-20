import React, { useState } from "react";
import { Box, Typography, Accordion, AccordionSummary, AccordionDetails, Link } from "@mui/material";
import ExpandMoreIcon from "@mui/icons-material/ExpandMore";

function Sidebar() {
    const [expanded, setExpanded] = useState(false);

    const handleChange = (panel) => (event, isExpanded) => {
        setExpanded(isExpanded ? panel : false);
    };

    return (
        <Box
            sx={{
                width: "250px",  
                bgcolor: "rgba(255, 255, 255, 0.8)",  
                padding: "20px",
                borderRadius: "10px",
                boxShadow: "2px 2px 10px rgba(0,0,0,0.1)"
            }}
        >
            <Typography variant="h6" sx={{ fontWeight: "bold", marginBottom: "10px" }}>
                Pipelines Overview
            </Typography>

            {/* Pipeline 1 */}
            <Accordion expanded={expanded === "panel1"} onChange={handleChange("panel1")}>
                <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography variant="subtitle1" fontWeight="bold">Pipeline 1</Typography>
                </AccordionSummary>
                <AccordionDetails>
                    <Typography variant="body2">
                        🔹 <strong>Pipeline 1</strong>: processes single raw label images and extracts information automatically. 
                        It runs all the modules except the Label Detection module.
                        It filters empty labels, performs image classification, applies OCR, and post-processes the OCR output.
                    </Typography>
                </AccordionDetails>
            </Accordion>

            {/* Pipeline 2 */}
            <Accordion expanded={expanded === "panel2"} onChange={handleChange("panel2")}>
                <AccordionSummary expandIcon={<ExpandMoreIcon />}>
                    <Typography variant="subtitle1" fontWeight="bold">Pipeline 2</Typography>
                </AccordionSummary>
                <AccordionDetails>
                    <Typography variant="body2">
                        🔹 <strong>Pipeline 2</strong>: processes multi raw label images and applies the same modules as Pipeline 1, 
                        with the addition of the Label Detection module. 
                        It performs object detection and crops out labels to create single-label images.
                    </Typography>
                </AccordionDetails>
            </Accordion>

            {/* Documentation Link */}
            <Box sx={{ marginTop: "20px", textAlign: "center" }}>
                <Typography variant="body2" sx={{ fontWeight: "bold", marginBottom: "5px" }}>
                    For more information, see:
                </Typography>
                <Link 
                    href="https://python-label-processing.readthedocs.io/en/latest/index.html" 
                    target="_blank" 
                    rel="noopener noreferrer"
                    sx={{ color: "#0073e6", fontSize: "0.9rem" }}
                >
                    <strong>ELIE Documentation 📖</strong>
                </Link>
            </Box>
        </Box>
    );
}

export default Sidebar;
