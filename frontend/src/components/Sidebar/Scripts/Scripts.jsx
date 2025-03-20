import React from 'react'
import { Collapse, List, ListItemButton, ListItemIcon, ListItemText } from '@mui/material'
import InboxIcon from '@mui/icons-material/MoveToInbox';
import ExpandLess from '@mui/icons-material/ExpandLess';
import ExpandMore from '@mui/icons-material/ExpandMore';

import FolderIcon from '@mui/icons-material/Folder';


function Scripts() {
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
                    <ListItemText primary="Scripts" />
                    {open ? <ExpandLess /> : <ExpandMore />}
                </ListItemButton>
                <Collapse in={open} timeout="auto" unmountOnExit>
                    <List component="div" disablePadding>
                    <ListItemButton sx={{ pl: 4 }}>
                        <ListItemIcon>
                        <FolderIcon />
                        </ListItemIcon>
                        <ListItemText primary="Postprocessing" />
                       
                    </ListItemButton>
                    <ListItemButton sx={{ pl: 4 }}>
                        <ListItemIcon>
                        <FolderIcon />
                        </ListItemIcon>
                        <ListItemText primary="Evaluation" />
                    </ListItemButton>
                    <ListItemButton sx={{ pl: 4 }}>
                        <ListItemIcon>
                        <FolderIcon />
                        </ListItemIcon>
                        <ListItemText primary="Image Processing" />
                    </ListItemButton>
                    </List>
                </Collapse>
        
        </>
        
    )
}

export default Scripts
