import React from "react";
import Box from "@mui/material/Box";
import Navbar from "./Navbar";
import Footer from "./Footer";
import Sidebar from "./Sidebar";
import backgroundImage from "../static/images/ELIE.png";

const Layout = ({ children }) => {
    return (
        <Box
            display="flex"
            flexDirection="column"
            minHeight="100vh"
            sx={{
                backgroundImage: `url(${backgroundImage})`,
                backgroundSize: "cover",
                backgroundPosition: "center",
                backgroundRepeat: "no-repeat",
                backgroundAttachment: "fixed",
            }}
        >
            <Navbar />

            <Box display="flex" flexGrow={1} padding="20px">
                <Sidebar />
                <Box flex={1} padding="20px">
                    {children}
                </Box>
            </Box>

            <Footer />
        </Box>
    );
};

export default Layout;
