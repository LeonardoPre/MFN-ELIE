import { AppBar, Toolbar, Typography } from "@mui/material";
import React from "react";
import styled from "@emotion/styled";

const StyledToolbar = styled(Toolbar)({
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    minHeight: "100px",  
});

function Navbar() {
    return (
        <AppBar position="sticky" sx={{ bgcolor: "#1a1a1a" }}>
            <StyledToolbar>
                <Typography 
                    variant="h5" 
                    sx={{ fontWeight: "bold", color: "white", textTransform: "uppercase" }}
                >
                    ELIE Pipelines
                </Typography>
            </StyledToolbar>
        </AppBar>
    );
}

export default Navbar;
