import { createTheme } from "@mui/material";

const LightPalette = {
    mode: "light",
    primary: {
        light: "#91bd0d",
        main: "#7da30b",
        dark: "#4c7400"
    },
    secondary: {
        light: "#5acbec",
        main: "#009ABA",
        dark: "#006c8a"
    },
    background: {
        default: "transparent",
        paper: "rgba(255, 255, 255, 0.8)"
    }
};

const DarkPalette = {
    mode: "dark",
    background: {
        default: "transparent",
        paper: "rgba(34, 34, 34, 0.8)"
    }
};

const Light = createTheme({ palette: LightPalette });
const Dark = createTheme({ palette: DarkPalette });

export default Light;
export { Light, Dark, LightPalette, DarkPalette };
