import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import logo from "../assets/logo.jpg";

function Navbar() {
  const [menuOpen, setMenuOpen] = useState(false);
  const navigate = useNavigate();

  const toggleMenu = () => {
    setMenuOpen(!menuOpen);
  };


  const handleLogout = () => {
    localStorage.removeItem("user"); 
    navigate("/");             
  };

  return (
    <nav className="flex flex-wrap items-center justify-between p-3 bg-gray-100">
      {/* Logo */}
      <img
        src={logo}
        className="h-14 w-14"
        alt="Notes App"
      />

      {/* Mobile Menu Button */}
      <div className="flex md:hidden">
        <button onClick={toggleMenu}>
          <img
            className={menuOpen ? "hidden" : "block"}
            src="https://img.icons8.com/fluent-systems-regular/2x/menu-squared-2.png"
            width="40"
            alt="Menu"
          />
          <img
            className={menuOpen ? "block" : "hidden"}
            src="https://img.icons8.com/fluent-systems-regular/2x/close-window.png"
            width="40"
            alt="Close"
          />
        </button>
      </div>

      {/* Navigation Links */}
      <div
        className={`w-full md:flex md:items-center md:w-auto ${
          menuOpen ? "block" : "hidden"
        }`}
      >
        <div className="md:ml-40 mt-5 md:mt-0 border-t-2 md:border-none">
          <Link
            to="/dashboard"
            className="block md:inline-block text-navy hover:text-teal-400 px-3 py-3"
          >
            Dashboard
          </Link>

          <Link
            to="/notes"
            className="block md:inline-block text-navy hover:text-teal-400 px-3 py-3"
          >
            Notes Management System
          </Link>
        </div>
      </div>

      {/* Logout Button */}
      <button
        onClick={handleLogout}
        className="hidden md:flex px-4 py-2 text-navy font-bold hover:bg-teal-600 hover:text-white rounded"
      >
        Logout
      </button>
    </nav>
  );
}

export default Navbar;
