import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import { TableProvider } from "./contexts/TableContext";
import Dashboard from "./pages/Dashboard";
import Warehouses from "./pages/Warehouses";
import Products from "./pages/Products";
import StockMovements from "./pages/StockMovements";
import Staff from "./pages/Staff";
import Suppliers from "./pages/Suppliers";

function App() {
  return (
    <TableProvider>
      <div className="app-container">
        <main className="app-main">
          <Routes>
            <Route path="/dashboard" element={<Dashboard />} />
            <Route path="/warehouses" element={<Warehouses />} />
            <Route path="/products" element={<Products />} />
            <Route path="/stock-movements" element={<StockMovements />} />
            <Route path="/staff" element={<Staff />} />
            <Route path="/suppliers" element={<Suppliers />} />
            <Route path="/" element={<Navigate to="/dashboard" replace />} />
            <Route path="*" element={<Navigate to="/dashboard" replace />} />
          </Routes>
        </main>
        <footer style={{ padding: "12px 16px", textAlign: "center", fontSize: "12px", opacity: 0.7 }}>
          <a href="https://github.com/BESSER-PEARL/BESSER" target="_blank" rel="noopener noreferrer" style={{ color: "inherit" }}>
            Built with BESSER
          </a>
        </footer>
      </div>
    </TableProvider>
  );
}
export default App;
