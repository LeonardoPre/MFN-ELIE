import React from 'react'
import { Collapse, List, ListItemButton, ListItemIcon, ListItemText } from '@mui/material'
import InboxIcon from '@mui/icons-material/MoveToInbox';
import ExpandLess from '@mui/icons-material/ExpandLess';
import ExpandMore from '@mui/icons-material/ExpandMore';
import ViewModuleIcon from '@mui/icons-material/ViewModule';


function Modules() {
    const [open, setOpen] = React.useState(false);
    

    const handleClick = () => {
        setOpen(!open);
      };

    return (
        <>
        <ListItemButton onClick={handleClick}>
                    <ListItemIcon>
                    <InboxIcon />
                    </ListItemIcon>
                    <ListItemText primary="Modules" />
                    {open ? <ExpandLess /> : <ExpandMore />}
                </ListItemButton>
                <Collapse in={open} timeout="auto" unmountOnExit>
                    <List component="div" disablePadding>
                    <ListItemButton sx={{ pl: 4 }}>
                        <ListItemIcon>
                        <ViewModuleIcon />
                        </ListItemIcon>
                        <ListItemText primary="Label Evaluation" />
                    </ListItemButton>
                    <ListItemButton sx={{ pl: 4 }}>
                        <ListItemIcon>
                        <ViewModuleIcon />
                        </ListItemIcon>
                        <ListItemText primary="Label Postprocessing" />
                    </ListItemButton>
                    <ListItemButton sx={{ pl: 4 }}>
                        <ListItemIcon>
                        <ViewModuleIcon />
                        </ListItemIcon>
                        <ListItemText primary="Label Processing" />
                    </ListItemButton>
                    </List>
                </Collapse>
                </>
    )
}

export default Modules
