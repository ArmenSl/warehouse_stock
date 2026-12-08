import React from "react";
import { useNavigate } from "react-router-dom";
import { TableBlock } from "../components/runtime/TableBlock";

const Suppliers: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-suppliers" style={{
            "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
            "minHeight": "100vh",
            "background": "#eef1f0",
            "color": "#1f2933"
          }}>
    <nav id="container_nav_6" className="assistant-nav-header" style={{
        "padding": "0 32px",
        "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
        "position": "sticky",
        "top": "0",
        "zIndex": 50,
        "display": "flex",
        "background": "#ffffff",
        "borderBottom": "1px solid #d3d9d6",
        "boxShadow": "0 1px 3px rgba(0,0,0,0.06)",
        "justifyContent": "space-between",
        "alignItems": "center",
        "minHeight": "64px"
      }}>
      <p id="text_6" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#1f2933"}}>{"StockBoard"}</p>
      <div id="Component_6" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_31" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_32" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/warehouses"); }} href="/warehouses" {...{"data-navigate-to": "warehouses"}}>{"Warehouses"}</a>
        <a id="link_33" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products" {...{"data-navigate-to": "products"}}>{"Products"}</a>
        <a id="link_34" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements" {...{"data-navigate-to": "stock-movements"}}>{"Stock Movements"}</a>
        <a id="link_35" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/staff"); }} href="/staff" {...{"data-navigate-to": "staff"}}>{"Staff"}</a>
        <a id="link_36" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(14, 92, 67, 0.1)",
            "color": "#0e5c43",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/suppliers"); }} href="/suppliers" {...{"data-navigate-to": "suppliers"}}>{"Suppliers"}</a>
      </div>
    </nav>
    <main id="container_main_6" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <section id="container_section_14" className="ds-section">
        <h1 id="h1_6" className="ds-heading">{"Suppliers"}</h1>
        <p id="p_16">{"Manage supplier contact details and review the companies supplying your products."}</p>
        <TableBlock id="table_supplier_suppliers" dataBinding={{"entity": "Supplier", "endpoint": "/supplier/", "row_key_fields": ["id"]}} options={{
              "columns": [
                { "column_type": "field", "field": "name", "label": "name", "type": "str" },
                { "column_type": "field", "field": "email", "label": "email", "type": "str" },
                { "column_type": "field", "field": "country", "label": "country", "type": "str" }
              ],
              "formColumns": [
                { "column_type": "field", "field": "name", "label": "name", "type": "str", "required": true, "defaultValue": null, "nullable": false },
                { "column_type": "field", "field": "email", "label": "email", "type": "str", "required": true, "defaultValue": null, "nullable": false },
                { "column_type": "field", "field": "country", "label": "country", "type": "str", "required": true, "defaultValue": null, "nullable": false },
                {
                  "column_type": "lookup",
                  "path": "product",
                  "field": "product",
                  "lookup_field": "name",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Product",
                  "type": "str",
                  "required": false
                }
              ]
            }} />
      </section>
    </main>    </div>
  );
};

export default Suppliers;
