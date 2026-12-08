import React from "react";
import { useNavigate } from "react-router-dom";
import { TableBlock } from "../components/runtime/TableBlock";

const Warehouses: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-warehouses" style={{
              "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
              "minHeight": "100vh",
              "background": "#eef1f0",
              "color": "#1f2933"
            }}>
    <nav id="container_nav_2" className="assistant-nav-header" style={{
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
      <p id="text_2" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#1f2933"}}>{"StockBoard"}</p>
      <div id="Component_2" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_6" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_7" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(14, 92, 67, 0.1)",
            "color": "#0e5c43",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/warehouses"); }} href="/warehouses" {...{"data-navigate-to": "warehouses"}}>{"Warehouses"}</a>
        <a id="link_8" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products" {...{"data-navigate-to": "products"}}>{"Products"}</a>
        <a id="link_9" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements" {...{"data-navigate-to": "stock-movements"}}>{"Stock Movements"}</a>
        <a id="link_10" style={{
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
    <main id="container_main_2" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <section id="container_section_6" className="app-intro">
        <div id="container_div_16" className="app-crumb">
          <a id="a_9" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard">{"Dashboard"}</a>
          <span id="span" style={{"marginLeft": "0.25em"}}>{"/ Warehouses"}</span>
        </div>
        <p id="p_4" className="app-eyebrow">{"Locations"}</p>
        <h1 id="h1_2">{"Warehouses"}</h1>
        <p id="p_5">{"Manage the locations that hold your inventory. Select a row to edit its details."}</p>
        <div id="container_div_17" className="app-actions">
          <a id="a_10" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products">{"Browse products →"}</a>
        </div>
      </section>
      <section id="container_section_7" className="app-content">
        <div id="container_div_18" className="ds-card">
          <TableBlock id="table-warehouse-warehouses" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Warehouse directory" options={{
              "showHeader": true,
              "stripedRows": false,
              "showPagination": true,
              "rowsPerPage": 5,
              "actionButtons": true,
              "columns": [
                {
                  "label": "Name",
                  "column_type": "field",
                  "field": "name",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "City",
                  "column_type": "field",
                  "field": "city",
                  "type": "str",
                  "required": true
                }
              ],
              "formColumns": [
                {
                  "column_type": "field",
                  "field": "name",
                  "label": "name",
                  "type": "str",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "city",
                  "label": "city",
                  "type": "str",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "lookup",
                  "path": "products",
                  "field": "products",
                  "lookup_field": "sku",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Product",
                  "type": "list",
                  "required": false
                },
                {
                  "column_type": "lookup",
                  "path": "managers",
                  "field": "managers",
                  "lookup_field": "email",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Staff",
                  "type": "list",
                  "required": false
                }
              ]
            }} dataBinding={{"entity": "Warehouse", "endpoint": "/warehouse/", "row_key_fields": ["id"]}} />
        </div>
        <p id="p_6" className="app-note">{"Use the table controls to add, edit or remove a warehouse. Review assigned products before removing a location."}</p>
      </section>
    </main>    </div>
  );
};

export default Warehouses;
