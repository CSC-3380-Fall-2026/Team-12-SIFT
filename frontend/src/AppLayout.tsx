import{ Outlet, useLocation } from "react-router-dom";
import { SiteNavbar } from "./components/Navbar/navbar";
import { HomeFooter } from "./components/HomeFooter";
import {MyBoardsMenu} from "./components/MyBoardsMenu";

//this contains the logic for site navbar
export function AppLayout(){
    //allows for location use to see what page
    const location = useLocation();

    //the different pages a person can be
    const isMyBoardsHome = location.pathname === "/";
    const isMainHome = location.pathname === "/mainhome";
    const isWorkspace = location.pathname === "/workspace";
    const isSettings = location.pathname === "/settings";

    return(
        <>
            <SiteNavbar
                showAuth={isMainHome} //login/register links
                showMyBoards={isWorkspace || isSettings} //the my boards button
                showWelcome={isMyBoardsHome} //the welcome user message
                showProfile={isMyBoardsHome || isWorkspace || isSettings} //the profile bit
            />

            <div className="app-body">
                {isMyBoardsHome && <MyBoardsMenu />}

                <main className="app-main">
                    <Outlet />
                </main>
            </div>

            {isMainHome && <HomeFooter />}
        </>
    );
}