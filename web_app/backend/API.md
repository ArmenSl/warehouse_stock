# Class_Diagram API

Generated from the domain model, like `api_contract.json` (the same facts, machine-readable) and the
frontend's typed client `src/api/generated/client.ts`. Regenerating the backend rewrites this file.

- Base URL: `VITE_API_URL` (default `http://localhost:8000`). Paths end with `/` except `/health` and `/statistics`.
- A relation is WRITTEN by its end name holding ids (`project: 3`, `tags: [1, 2]`) and READ back as a
  foreign-key column (`project_id`) on the record that holds it; lists of related records come from the
  relation routes or `?detailed=true`.
- Errors: a route's own error is `{"error": str, "message": str | object, "detail": str | object}` (show `detail`);
  request validation (422) is `{"detail": [{"loc": [..., field], "msg": str, "type": str}]}`;
  an unexpected failure is a plain-text 500 `Internal Server Error`.

## Enumerations

- `MovementDirection`: "IN" | "OUT"
- `MovementReason`: "purchase" | "sale" | "return" | "adjustment"

## Product

- Primary key `id` (int); path parameter `product_id` (int).
- Record (what reads return): `id` int, `name` str, `quantityInStock` int, `reorderLevel` int, `sku` str, `unitPrice` float, `supplier_id` int, `warehouse_id` int
- `ProductCreate` (POST and PUT body; PUT replaces every field): `name` (str, required), `quantityInStock` (int, required), `reorderLevel` (int, required), `sku` (str, required), `unitPrice` (float, required), `supplier` (int, required), `stockMovements` (int[], optional, nullable), `managers` (int[], optional, nullable), `warehouse` (int, required)
- `?detailed=true` adds: `supplier` Supplier | null, `warehouse` Warehouse | null, `managers` Staff[], `stockMovements` StockMovement[]

- `GET /product/`; query `detailed` bool = false -> `Product[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /product/count/` -> `{"count": int}`
- `GET /product/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": Product[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /product/search/`; query `name` str (substring match), `quantityInStock` int, `reorderLevel` int, `sku` str (substring match), `unitPrice` float -> `Product[]` (a JSON array)
- `GET /product/{product_id}/` -> `{"product": Product, "staff_ids": int[], "stockMovements_ids": int[]}` (the record is under `"product"`)
- `POST /product/`; body `ProductCreate` -> `{"product": Product, "staff_ids": int[], "stockMovements_ids": int[]}` (the record is under `"product"`)
- `POST /product/bulk/`; body `ProductCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /product/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /product/{product_id}/`; body `ProductCreate` -> `{"product": Product, "staff_ids": int[], "stockMovements_ids": int[]}` (the record is under `"product"`)
- `DELETE /product/{product_id}/` -> `Product` record
- `POST /product/{product_id}/managers/{staff_id}/` -> `{"message": str}`
- `DELETE /product/{product_id}/managers/{staff_id}/` -> `{"message": str}`
- `GET /product/{product_id}/managers/` -> `{"product_id": id, "managers_count": int, "managers": Staff[]}`
- `GET /product/{product_id}/stockMovements/` -> `{"product_id": id, "stockMovements_count": int, "stockMovements": StockMovement[]}`

## Staff

- Primary key `id` (int); path parameter `staff_id` (int).
- Record (what reads return): `id` int, `email` str, `fullName` str, `role` str, `username` str
- `StaffCreate` (POST and PUT body; PUT replaces every field): `email` (str, required), `fullName` (str, required), `role` (str, required), `username` (str, required), `performedMovements` (int[], optional, nullable), `products` (int[], optional, nullable), `warehouses` (int[], optional, nullable)
- `?detailed=true` adds: `products` Product[], `warehouses` Warehouse[], `performedMovements` StockMovement[]

- `GET /staff/`; query `detailed` bool = false -> `Staff[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /staff/count/` -> `{"count": int}`
- `GET /staff/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": Staff[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /staff/search/`; query `email` str (substring match), `fullName` str (substring match), `role` str (substring match), `username` str (substring match) -> `Staff[]` (a JSON array)
- `GET /staff/{staff_id}/` -> `{"staff": Staff, "product_ids": int[], "warehouse_ids": int[], "performedMovements_ids": int[]}` (the record is under `"staff"`)
- `POST /staff/`; body `StaffCreate` -> `{"staff": Staff, "product_ids": int[], "warehouse_ids": int[], "performedMovements_ids": int[]}` (the record is under `"staff"`)
- `POST /staff/bulk/`; body `StaffCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /staff/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /staff/{staff_id}/`; body `StaffCreate` -> `{"staff": Staff, "product_ids": int[], "warehouse_ids": int[], "performedMovements_ids": int[]}` (the record is under `"staff"`)
- `DELETE /staff/{staff_id}/` -> `Staff` record
- `POST /staff/{staff_id}/products/{product_id}/` -> `{"message": str}`
- `DELETE /staff/{staff_id}/products/{product_id}/` -> `{"message": str}`
- `GET /staff/{staff_id}/products/` -> `{"staff_id": id, "products_count": int, "products": Product[]}`
- `POST /staff/{staff_id}/warehouses/{warehouse_id}/` -> `{"message": str}`
- `DELETE /staff/{staff_id}/warehouses/{warehouse_id}/` -> `{"message": str}`
- `GET /staff/{staff_id}/warehouses/` -> `{"staff_id": id, "warehouses_count": int, "warehouses": Warehouse[]}`
- `GET /staff/{staff_id}/performedMovements/` -> `{"staff_id": id, "performedMovements_count": int, "performedMovements": StockMovement[]}`

## StockMovement

- Primary key `id` (int); path parameter `stockmovement_id` (int).
- Record (what reads return): `id` int, `date` datetime, `direction` "IN" | "OUT", `quantity` int, `reason` "purchase" | "sale" | "return" | "adjustment", `performedBy_id` int, `product_id` int
- `StockMovementCreate` (POST and PUT body; PUT replaces every field): `date` (datetime, required), `direction` ("IN" | "OUT", required), `quantity` (int, required), `reason` ("purchase" | "sale" | "return" | "adjustment", required), `performedBy` (int, required), `product` (int, required)
- `?detailed=true` adds: `performedBy` Staff | null, `product` Product | null

- `GET /stockmovement/`; query `detailed` bool = false -> `StockMovement[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /stockmovement/count/` -> `{"count": int}`
- `GET /stockmovement/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": StockMovement[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /stockmovement/search/`; query `quantity` int -> `StockMovement[]` (a JSON array)
- `GET /stockmovement/{stockmovement_id}/` -> `{"stockmovement": StockMovement}` (the record is under `"stockmovement"`)
- `POST /stockmovement/`; body `StockMovementCreate` -> `StockMovement` record
- `POST /stockmovement/bulk/`; body `StockMovementCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /stockmovement/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /stockmovement/{stockmovement_id}/`; body `StockMovementCreate` -> `StockMovement` record
- `DELETE /stockmovement/{stockmovement_id}/` -> `StockMovement` record

## Supplier

- Primary key `id` (int); path parameter `supplier_id` (int).
- Record (what reads return): `id` int, `country` str, `email` str, `name` str
- `SupplierCreate` (POST and PUT body; PUT replaces every field): `country` (str, required), `email` (str, required), `name` (str, required), `product` (int[], optional, nullable)
- `?detailed=true` adds: `product` Product[]

- `GET /supplier/`; query `detailed` bool = false -> `Supplier[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /supplier/count/` -> `{"count": int}`
- `GET /supplier/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": Supplier[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /supplier/search/`; query `country` str (substring match), `email` str (substring match), `name` str (substring match) -> `Supplier[]` (a JSON array)
- `GET /supplier/{supplier_id}/` -> `{"supplier": Supplier, "product_ids": int[]}` (the record is under `"supplier"`)
- `POST /supplier/`; body `SupplierCreate` -> `{"supplier": Supplier, "product_ids": int[]}` (the record is under `"supplier"`)
- `POST /supplier/bulk/`; body `SupplierCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /supplier/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /supplier/{supplier_id}/`; body `SupplierCreate` -> `{"supplier": Supplier, "product_ids": int[]}` (the record is under `"supplier"`)
- `DELETE /supplier/{supplier_id}/` -> `Supplier` record
- `GET /supplier/{supplier_id}/product/` -> `{"supplier_id": id, "product_count": int, "product": Product[]}`

## Warehouse

- Primary key `id` (int); path parameter `warehouse_id` (int).
- Record (what reads return): `id` int, `city` str, `name` str
- `WarehouseCreate` (POST and PUT body; PUT replaces every field): `city` (str, required), `name` (str, required), `products` (int[], optional, nullable), `managers` (int[], optional, nullable)
- `?detailed=true` adds: `managers` Staff[], `products` Product[]

- `GET /warehouse/`; query `detailed` bool = false -> `Warehouse[]` (a JSON array); with `?detailed=true` each record also carries its relations (see the class)
- `GET /warehouse/count/` -> `{"count": int}`
- `GET /warehouse/paginated/`; query `skip` int = 0, `limit` int = 100, `detailed` bool = false -> `{"total": int, "skip": int, "limit": int, "data": Warehouse[]}`; with `detailed=true` and relations each item of `data` is shaped like GET by id
- `GET /warehouse/search/`; query `city` str (substring match), `name` str (substring match) -> `Warehouse[]` (a JSON array)
- `GET /warehouse/{warehouse_id}/` -> `{"warehouse": Warehouse, "staff_ids": int[], "products_ids": int[]}` (the record is under `"warehouse"`)
- `POST /warehouse/`; body `WarehouseCreate` -> `{"warehouse": Warehouse, "staff_ids": int[], "products_ids": int[]}` (the record is under `"warehouse"`)
- `POST /warehouse/bulk/`; body `WarehouseCreate[]` (a JSON array) -> `{"created_count": int, "created_ids": int[], "message": str}`
- `DELETE /warehouse/bulk/`; body `int[]` (a JSON array of ids) -> `{"deleted_count": int, "not_found": int[], "message": str}`
- `PUT /warehouse/{warehouse_id}/`; body `WarehouseCreate` -> `{"warehouse": Warehouse, "staff_ids": int[], "products_ids": int[]}` (the record is under `"warehouse"`)
- `DELETE /warehouse/{warehouse_id}/` -> `Warehouse` record
- `POST /warehouse/{warehouse_id}/managers/{staff_id}/` -> `{"message": str}`
- `DELETE /warehouse/{warehouse_id}/managers/{staff_id}/` -> `{"message": str}`
- `GET /warehouse/{warehouse_id}/managers/` -> `{"warehouse_id": id, "managers_count": int, "managers": Staff[]}`
- `GET /warehouse/{warehouse_id}/products/` -> `{"warehouse_id": id, "products_count": int, "products": Product[]}`

## System

- `GET /` -> `{"name": str, "version": str, "status": str}`
- `GET /health` -> `{"status": str, "timestamp": str, "database": str}`
- `GET /statistics` -> `{"<class>_count": int, ..., "total_entities": int}`
