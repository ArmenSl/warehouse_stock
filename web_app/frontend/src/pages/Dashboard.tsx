import React from "react";
import { useNavigate } from "react-router-dom";
import { ChartBlock } from "../components/runtime/ChartBlock";
import { TableBlock } from "../components/runtime/TableBlock";
import { MetricCardBlock } from "../components/runtime/MetricCardBlock";

const Dashboard: React.FC = () => {
  const navigate = useNavigate();
  return (
    <div id="page-dashboard" style={{
    "fontFamily": "'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif",
    "minHeight": "100vh",
    "background": "#eef1f0",
    "color": "#1f2933"
  }}>
    <nav id="container_nav" className="assistant-nav-header" style={{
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
      <p id="text" style={{"fontSize": "1.25rem", "fontWeight": "700", "letterSpacing": "-0.01em", "color": "#1f2933"}}>{"StockBoard"}</p>
      <div id="Component" style={{"display": "flex", "alignItems": "center", "gap": "4px"}}>
        <a id="link" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "600",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "rgba(14, 92, 67, 0.1)",
            "color": "#0e5c43",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/dashboard"); }} href="/dashboard" {...{"data-navigate-to": "dashboard"}}>{"Dashboard"}</a>
        <a id="link_2" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/warehouses"); }} href="/warehouses" {...{"data-navigate-to": "warehouses"}}>{"Warehouses"}</a>
        <a id="link_3" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products" {...{"data-navigate-to": "products"}}>{"Products"}</a>
        <a id="link_4" style={{
            "padding": "8px 16px",
            "fontSize": "0.9rem",
            "fontWeight": "500",
            "textDecoration": "none",
            "transition": "all 0.2s",
            "background": "transparent",
            "color": "#5f6c66",
            "borderRadius": "4px"
          }} onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements" {...{"data-navigate-to": "stock-movements"}}>{"Stock Movements"}</a>
        <a id="link_5" style={{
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
    <main id="container_main" className="assistant-main" style={{"padding": "24px 16px", "margin": "0 auto", "maxWidth": "1200px"}}>
      <section id="container_section" className="app-intro">
        <div id="container_div" className="app-banner">
          <div id="container_div_2">
            <p id="p" className="app-eyebrow">{"StockBoard / workspace"}</p>
            <h1 id="h1">{"Operational overview"}</h1>
            <p id="p_2">{"Keep warehouses, inventory and stock activity in one clear view."}</p>
          </div>
          <a id="a" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products">{"Open products →"}</a>
        </div>
        <div id="container_div_3" className="app-actions">
          <a id="a_2" className="ds-btn ds-btn-primary" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products">{"Manage products"}</a>
          <a id="a_3" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements">{"Record a movement →"}</a>
        </div>
      </section>
      <section id="container_section_2" className="ds-section">
        <div id="container_div_4" className="ds-grid-3">
          <div id="container_div_5" className="app-metrics app-metrics--fit-2">
            <h2 id="h2" className="ds-heading">{"Warehouses"}</h2>
            <div id="container_div_6" className="ds-card">
              <MetricCardBlock id="metric_card" className="metric-card-component" styles={{"width": "100%", "margin": "8px 0", "minHeight": "140px"}} metric={{
                  "metricTitle": "Total warehouses",
                  "format": "number",
                  "valueColor": "#2c3e50",
                  "valueSize": 32,
                  "showTrend": false,
                  "positiveColor": "#27ae60",
                  "negativeColor": "#e74c3c",
                  "value": 0
                }} dataBinding={{"entity": "Warehouse", "endpoint": "/warehouse/", "row_key_fields": ["id"], "aggregation": "count"}} />
              <a id="a_4" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/warehouses"); }} href="/warehouses">{"View warehouses →"}</a>
            </div>
          </div>
          <div id="container_div_7" className="app-metrics app-metrics--fit-2">
            <h2 id="h2_2" className="ds-heading">{"Products"}</h2>
            <div id="container_div_8" className="ds-card">
              <MetricCardBlock id="metric_card_2" className="metric-card-component" styles={{"width": "100%", "margin": "8px 0", "minHeight": "140px"}} metric={{
                  "metricTitle": "Total products",
                  "format": "number",
                  "valueColor": "#2c3e50",
                  "valueSize": 32,
                  "showTrend": false,
                  "positiveColor": "#27ae60",
                  "negativeColor": "#e74c3c",
                  "value": 0
                }} dataBinding={{"entity": "Product", "endpoint": "/product/", "row_key_fields": ["id"], "aggregation": "count"}} />
              <a id="a_5" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products">{"View products →"}</a>
            </div>
          </div>
          <div id="container_div_9" className="app-metrics app-metrics--fit-2">
            <h2 id="h2_3" className="ds-heading">{"Units on hand"}</h2>
            <div id="container_div_10" className="ds-card">
              <MetricCardBlock id="metric_card_3" className="metric-card-component" styles={{"width": "100%", "margin": "8px 0", "minHeight": "140px"}} metric={{
                  "metricTitle": "On-hand stock (units)",
                  "format": "number",
                  "valueColor": "#2c3e50",
                  "valueSize": 32,
                  "showTrend": false,
                  "positiveColor": "#27ae60",
                  "negativeColor": "#e74c3c",
                  "value": 0
                }} dataBinding={{"entity": "Product", "endpoint": "/product/", "row_key_fields": ["id"], "data_field": "quantityInStock", "aggregation": "sum"}} />
              <a id="a_6" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products">{"Review inventory →"}</a>
            </div>
          </div>
        </div>
      </section>
      <section id="container_section_3" className="app-content">
        <div id="container_div_11" className="ds-card">
          <h2 id="h2_4" className="ds-heading">{"Stock movement by direction"}</h2>
          <p id="p_3" className="app-note">{"Compare units received and dispatched across recorded movements."}</p>
          <ChartBlock id="Units_moved_by_direction" className="bar-chart-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "400px", "borderRadius": "12px"}} chartType="bar-chart" title="Units moved by direction" color="#3498db" chart={{
              "barWidth": 30,
              "orientation": "vertical",
              "showGrid": true,
              "showLegend": true,
              "showTooltip": true,
              "stacked": false,
              "animate": true,
              "legendPosition": "top",
              "gridColor": "#e0e0e0",
              "barGap": 4
            }} series={[
              {
                "name": "Quantity",
                "label": "Quantity",
                "color": "#3498db",
                "dataSource": "stockmovement",
                "endpoint": "/stockmovement/",
                "labelField": "direction",
                "dataField": "quantity",
                "aggregation": "sum"
              }
            ]} />
        </div>
      </section>
      <section id="container_section_4" className="app-content">
        <div id="container_div_12" className="app-section-head">
          <a id="a_7" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/products"); }} href="/products">{"View all products →"}</a>
        </div>
        <div id="container_div_13" className="ds-card">
          <TableBlock id="table-product-dashboard" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Inventory snapshot" options={{
              "showHeader": true,
              "stripedRows": false,
              "showPagination": true,
              "rowsPerPage": 5,
              "actionButtons": false,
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
      </section>
      <section id="container_section_5" className="app-content">
        <div id="container_div_14" className="app-section-head">
          <a id="a_8" className="app-link" onClick={(e) => { if (e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return; e.preventDefault(); navigate("/stock-movements"); }} href="/stock-movements">{"View all movements →"}</a>
        </div>
        <div id="container_div_15" className="ds-card">
          <TableBlock id="table-stockmovement-dashboard" className="table-component" styles={{"width": "100%", "margin": "12px 0", "minHeight": "300px", "borderRadius": "12px"}} title="Movement log" options={{
              "showHeader": true,
              "stripedRows": false,
              "showPagination": true,
              "rowsPerPage": 5,
              "actionButtons": false,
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
      </section>
    </main>    </div>
  );
};

export default Dashboard;
