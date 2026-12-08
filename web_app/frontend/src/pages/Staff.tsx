import React from "react";
import { useNavigate } from "react-router-dom";
import { TableBlock } from "../components/runtime/TableBlock";

const Staff: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-staff" style={{
              "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
              "minHeight": "100vh",
              "background": "#eef1f0",
              "color": "#1f2933"
            }}>
    <nav id="container_nav_5" className="assistant-nav-header" style={{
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
      <p id="text_5" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#1f2933"}}>{"StockBoard"}</p>
      <div id="Component_5" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_21" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_22" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/warehouses"); }} href="/warehouses" {...{"data-navigate-to": "warehouses"}}>{"Warehouses"}</a>
        <a id="link_23" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products" {...{"data-navigate-to": "products"}}>{"Products"}</a>
        <a id="link_24" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements" {...{"data-navigate-to": "stock-movements"}}>{"Stock Movements"}</a>
        <a id="link_25" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(14, 92, 67, 0.1)",
            "color": "#0e5c43",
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
    <main id="container_main_5" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <section id="container_section_12" className="app-intro">
        <div id="container_div_27" className="app-crumb">
          <a id="a_15" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard">{"Dashboard"}</a>
          <span id="span_4" style={{"marginLeft": "0.25em"}}>{"/ Staff"}</span>
        </div>
        <p id="p_13" className="app-eyebrow">{"People & access"}</p>
        <h1 id="h1_5">{"Team & access"}</h1>
        <p id="p_14">{"Maintain staff contact details and roles for the people working with inventory."}</p>
        <div id="container_div_28" className="app-actions">
          <a id="a_16" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/warehouses"); }} href="/warehouses">{"View warehouse locations →"}</a>
        </div>
      </section>
      <section id="container_section_13" className="app-content">
        <div id="container_div_29" className="ds-card">
          <TableBlock id="table-staff-staff" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Staff directory" options={{
              "showHeader": true,
              "stripedRows": false,
              "showPagination": true,
              "rowsPerPage": 5,
              "actionButtons": true,
              "columns": [
                {
                  "label": "Username",
                  "column_type": "field",
                  "field": "username",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "Full name",
                  "column_type": "field",
                  "field": "fullName",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "Email",
                  "column_type": "field",
                  "field": "email",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "Role",
                  "column_type": "field",
                  "field": "role",
                  "type": "str",
                  "required": true
                }
              ],
              "formColumns": [
                {
                  "column_type": "field",
                  "field": "username",
                  "label": "username",
                  "type": "str",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "fullName",
                  "label": "fullName",
                  "type": "str",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "email",
                  "label": "email",
                  "type": "str",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "role",
                  "label": "role",
                  "type": "str",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "lookup",
                  "path": "performedMovements",
                  "field": "performedMovements",
                  "lookup_field": "date",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "StockMovement",
                  "type": "list",
                  "required": false
                },
                {
                  "column_type": "lookup",
                  "path": "warehouses",
                  "field": "warehouses",
                  "lookup_field": "name",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Warehouse",
                  "type": "list",
                  "required": false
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
                }
              ]
            }} dataBinding={{"entity": "Staff", "endpoint": "/staff/", "row_key_fields": ["id"]}} />
        </div>
        <p id="p_15" className="app-note">{"Select a staff member in the table to update their details. Review movement records before removing an account."}</p>
      </section>
    </main>    </div>
  );
};

export default Staff;
