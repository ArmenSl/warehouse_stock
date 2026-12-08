import React from "react";
import { useNavigate } from "react-router-dom";
import { TableBlock } from "../components/runtime/TableBlock";

const StockMovements: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-stock-movements" style={{
              "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
              "minHeight": "100vh",
              "background": "#eef1f0",
              "color": "#1f2933"
            }}>
    <nav id="container_nav_4" className="assistant-nav-header" style={{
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
      <p id="text_4" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#1f2933"}}>{"StockBoard"}</p>
      <div id="Component_4" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_16" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_17" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/warehouses"); }} href="/warehouses" {...{"data-navigate-to": "warehouses"}}>{"Warehouses"}</a>
        <a id="link_18" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products" {...{"data-navigate-to": "products"}}>{"Products"}</a>
        <a id="link_19" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(14, 92, 67, 0.1)",
            "color": "#0e5c43",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements" {...{"data-navigate-to": "stock-movements"}}>{"Stock Movements"}</a>
        <a id="link_20" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/staff"); }} href="/staff" {...{"data-navigate-to": "staff"}}>{"Staff"}</a>
        <a id="link-suppliers" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/suppliers"); }} href="/suppliers" {...{"data-navigate-to": "suppliers"}}>{"Suppliers"}</a>
      </div>
    </nav>
    <main id="container_main_4" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <section id="container_section_10" className="app-intro">
        <div id="container_div_23" className="app-crumb">
          <a id="a_13" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard">{"Dashboard"}</a>
          <span id="span_3" style={{"marginLeft": "0.25em"}}>{"/ Stock Movements"}</span>
        </div>
        <p id="p_10" className="app-eyebrow">{"Activity ledger"}</p>
        <h1 id="h1_4">{"Stock Movements"}</h1>
        <p id="p_11">{"Track each receipt and dispatch alongside its product and the staff member who performed it."}</p>
        <div id="container_div_24" className="app-actions">
          <a id="a_14" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products">{"Review product stock →"}</a>
        </div>
      </section>
      <section id="container_section_11" className="app-content">
        <div id="container_div_25" className="ds-card">
          <TableBlock id="table-stockmovement-stock-movements" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Movement records" options={{
              "showHeader": true,
              "stripedRows": false,
              "showPagination": true,
              "rowsPerPage": 5,
              "actionButtons": true,
              "columns": [
                {
                  "label": "Date",
                  "column_type": "field",
                  "field": "date",
                  "type": "datetime",
                  "required": true
                },
                {
                  "label": "Quantity",
                  "column_type": "field",
                  "field": "quantity",
                  "type": "int",
                  "required": true
                },
                {
                  "label": "Direction",
                  "column_type": "field",
                  "field": "direction",
                  "type": "enum",
                  "options": [
                    "IN",
                    "OUT"
                  ],
                  "required": true
                },
                {
                  "label": "Reason",
                  "column_type": "field",
                  "field": "reason",
                  "type": "enum",
                  "options": [
                    "purchase",
                    "sale",
                    "return",
                    "adjustment"
                  ],
                  "required": true
                },
                {
                  "label": "Product",
                  "column_type": "lookup",
                  "path": "product",
                  "field": "product",
                  "lookup_field": "sku",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Product",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "Performed by",
                  "column_type": "lookup",
                  "path": "performedBy",
                  "field": "performedBy",
                  "lookup_field": "email",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Staff",
                  "type": "str",
                  "required": true
                }
              ],
              "formColumns": [
                {
                  "column_type": "field",
                  "field": "date",
                  "label": "date",
                  "type": "datetime",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "quantity",
                  "label": "quantity",
                  "type": "int",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "direction",
                  "label": "direction",
                  "type": "enum",
                  "required": true,
                  "defaultValue": null,
                  "options": [
                    "IN",
                    "OUT"
                  ],
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "reason",
                  "label": "reason",
                  "type": "enum",
                  "required": true,
                  "defaultValue": null,
                  "options": [
                    "purchase",
                    "sale",
                    "return",
                    "adjustment"
                  ],
                  "nullable": false
                },
                {
                  "column_type": "lookup",
                  "path": "product",
                  "field": "product",
                  "lookup_field": "sku",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Product",
                  "type": "str",
                  "required": true
                },
                {
                  "column_type": "lookup",
                  "path": "performedBy",
                  "field": "performedBy",
                  "lookup_field": "email",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Staff",
                  "type": "str",
                  "required": true
                }
              ]
            }} dataBinding={{"entity": "StockMovement", "endpoint": "/stockmovement/", "row_key_fields": ["id"]}} />
        </div>
        <div id="container_div_26" className="app-callout">
          <p id="p_12">{"IN records received units; OUT records dispatched units. Check available product stock before recording a dispatch."}</p>
        </div>
      </section>
    </main>    </div>
  );
};

export default StockMovements;
