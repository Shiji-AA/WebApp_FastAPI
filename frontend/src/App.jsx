import React from 'react'
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import EditProduct from './components/EditProduct';
import AddProduct from './components/AddProduct';
import Dashboard from './pages/Dashboard';
import Register from './components/Register';
import Login from './components/Login';
import { Toaster } from 'react-hot-toast';
function App() {
  return (
    <Router>  
        <Toaster position='top-right'/>     
      <Routes>        
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/editproduct/:id" element={<EditProduct />} /> 
        <Route path="/addproduct" element={<AddProduct />} />
        <Route path="/register" element={<Register />} />
        <Route path="/" element={<Login/>} />
     </Routes>
    </Router>
  )
}

export default App