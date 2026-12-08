import React from "react";
import { useNavigate } from "react-router-dom";
import { TableBlock } from "../components/runtime/TableBlock";

const Products: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-products" style={{
            "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
            "minHeight": "100vh",
            "background": "#eef1f0",
            "color": "#1f2933"
          }}>
    <nav id="container_nav_3" className="assistant-nav-header" style={{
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
      <p id="text_3" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#1f2933"}}>{"StockBoard"}</p>
      <div id="Component_3" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link_11" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_12" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/warehouses"); }} href="/warehouses" {...{"data-navigate-to": "warehouses"}}>{"Warehouses"}</a>
        <a id="link_13" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(14, 92, 67, 0.1)",
            "color": "#0e5c43",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products" {...{"data-navigate-to": "products"}}>{"Products"}</a>
        <a id="link_14" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements" {...{"data-navigate-to": "stock-movements"}}>{"Stock Movements"}</a>
        <a id="link_15" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/staff"); }} href="/staff" {...{"data-navigate-to": "staff"}}>{"Staff"}</a>
        <a id="link_16" style={{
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
    <main id="container_main_3" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <section id="container_section_8" className="app-intro">
        <div id="container_div_19" className="app-crumb">
          <a id="a_11" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard">{"Dashboard"}</a>
          <span id="span_2" style={{"marginLeft": "0.25em"}}>{"/ Products"}</span>
        </div>
        <p id="p_7" className="app-eyebrow">{"Inventory"}</p>
        <h1 id="h1_3">{"Products"}</h1>
        <p id="p_8">{"Review stock against reorder levels and maintain product details by warehouse."}</p>
        <div id="container_div_20" className="app-actions">
          <a id="a_12" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements">{"See stock movements →"}</a>
        </div>
      </section>
      <section id="container_section_9" className="app-content">
        <div id="container_div_21" className="ds-card">
          <TableBlock id="table-product-products" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Product inventory" options={{
              "showHeader": true,
              "stripedRows": false,
              "showPagination": true,
              "rowsPerPage": 5,
              "actionButtons": true,
              "columns": [
                {
                  "label": "Sku",
                  "column_type": "field",
                  "field": "sku",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "Name",
                  "column_type": "field",
                  "field": "name",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "Unit price",
                  "column_type": "field",
                  "field": "unitPrice",
                  "type": "float",
                  "required": true
                },
                {
                  "label": "Quantity in stock",
                  "column_type": "field",
                  "field": "quantityInStock",
                  "type": "int",
                  "required": true
                },
                {
                  "label": "Reorder level",
                  "column_type": "field",
                  "field": "reorderLevel",
                  "type": "int",
                  "required": true
                },
                {
                  "label": "Supplier",
                  "column_type": "lookup",
                  "field": "supplier",
                  "lookup_field": "name",
                  "target_field": "id",
                  "entity": "Supplier",
                  "type": "str",
                  "required": true
                }
              ],
              "formColumns": [
                {
                  "column_type": "field",
                  "field": "sku",
                  "label": "sku",
                  "type": "str",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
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
                  "field": "unitPrice",
                  "label": "unitPrice",
                  "type": "float",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "quantityInStock",
                  "label": "quantityInStock",
                  "type": "int",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "field",
                  "field": "reorderLevel",
                  "label": "reorderLevel",
                  "type": "int",
                  "required": true,
                  "defaultValue": null,
                  "nullable": false
                },
                {
                  "column_type": "lookup",
                  "path": "supplier",
                  "field": "supplier",
                  "lookup_field": "name",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Supplier",
                  "type": "str",
                  "required": true
                },
                {
                  "column_type": "lookup",
                  "path": "warehouse",
                  "field": "warehouse",
                  "lookup_field": "name",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "Warehouse",
                  "type": "str",
                  "required": true
                },
                {
                  "column_type": "lookup",
                  "path": "stockMovements",
                  "field": "stockMovements",
                  "lookup_field": "date",
                  "target_field": "id",
                  "target_type": "int",
                  "entity": "StockMovement",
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
            }} dataBinding={{"entity": "Product", "endpoint": "/product/", "row_key_fields": ["id"]}} />
        </div>
        <div id="container_div_low_stock" className="ds-card">
          <TableBlock id="table-product-low-stock" className="table-component" title="At or below reorder level" options={{
              "showHeader": true,
              "stripedRows": false,
              "showPagination": true,
              "rowsPerPage": 5,
              "emptyText": "No products are at or below their reorder level.",
              "columns": [
                {
                  "label": "Sku",
                  "column_type": "field",
                  "field": "sku",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "Name",
                  "column_type": "field",
                  "field": "name",
                  "type": "str",
                  "required": true
                },
                {
                  "label": "Quantity in stock",
                  "column_type": "field",
                  "field": "quantityInStock",
                  "type": "int",
                  "required": true
                },
                {
                  "label": "Reorder level",
                  "column_type": "field",
                  "field": "reorderLevel",
                  "type": "int",
                  "required": true
                }
              ]
            }} dataBinding={{"entity": "Product", "endpoint": "/product/low-stock", "row_key_fields": ["id"]}} />
        </div>
        <div id="container_div_22" className="app-callout">
          <p id="p_9">{"When units on hand reach or fall below the reorder level, the product needs attention. Record receipts and dispatches in Stock Movements."}</p>
        </div>
      </section>
    </main>    </div>
  );
};

export default Products;
