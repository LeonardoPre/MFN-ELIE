import React from 'react'
import Grid from '@mui/material/Grid2';
import Box from '@mui/material/Box';
import Link from '@mui/material/Link';
import MfN  from './MfN';
import  Leibniz from './Leibniz';

// const Item = styled(Paper)(({ theme }) => ({
//     backgroundColor: '#fff',
//     ...theme.typography.body2,
//     padding: theme.spacing(1),
//     textAlign: 'center',
//     color: theme.palette.text.secondary,
//     ...theme.applyStyles('dark', {
//       backgroundColor: '#1A2027',
//     }),
//   }));

  const hoverImageStyles = {
    height: 116,
    display: "block",
    margin: "auto",
    width: "90%",
    transition: "width 0.1s",
    "&:hover": { width: "100%" }
};  

function Footer() {
    return (
        <Box
                sx={{
                    bgcolor: "#1a1a1a",
                    color: "white",
                    px: 1,
                    pt: 5,
                    pb: 10,
                    "& .MuiGrid2-container": {
                        justifyContent: "center",
                        gap: 2,
                        "&  .MuiGrid2-container": {
                            mt: 2
                        }
                    }
                }}
            >
        <Grid container spacing={2}>
            <Grid>
                <Link
                    icon="none"
                    // href={t("mfn_url")}
                    target="_blank"
                    sx={{ color: "inherit" }}
                >
                    <MfN sx={hoverImageStyles} />
                </Link>
            </Grid>
            <Grid>
                <Link
                    
                    icon="none"
                    // href={t("leibniz_url")}
                    target="_blank"
                    sx={{ color: "inherit" }}
                >
                    <Leibniz sx={hoverImageStyles} />
                </Link>
            </Grid>
        </Grid>
            </Box>      
    )
}

export default Footer
