// The records and request bodies of the backend API, generated from the domain model
// "Class_Diagram" with the backend (its api_contract.json and API.md say the same).
// Regenerating rewrites this file: put your own types elsewhere.
//
// A relation is written and read under different keys: a create/update body WRITES the
// association end with ids (`<Class>Create`), a record READ back carries the foreign-key
// column `<end>_id` of the side that holds it (`<Class>`). A name this file derives that is
// already a class or enumeration of the model gets a number (`TaskCreate2`).

export type MovementDirection = "IN" | "OUT";
export type MovementReason = "purchase" | "sale" | "return" | "adjustment";
/** Product as every read returns it. */
export interface Product {
  id: number;
  name: string;
  quantityInStock: number;
  reorderLevel: number;
  sku: string;
  unitPrice: number;
  supplier_id: number;
  warehouse_id: number;
}

/** The body that creates or updates Product (PUT replaces every field). */
export interface ProductCreate {
  name: string;
  quantityInStock: number;
  reorderLevel: number;
  sku: string;
  unitPrice: number;
  supplier: number;
  stockMovements?: number[] | null;
  managers?: number[] | null;
  warehouse: number;
}

/** Product with its related records (GET /product/?detailed=true). */
export interface ProductDetailed extends Product {
  supplier: Supplier | null;
  warehouse: Warehouse | null;
  managers: Staff[];
  stockMovements: StockMovement[];
}

/** Filters of GET /product/search/: text matches a substring, any other value exactly. */
export interface ProductSearch {
  name?: string;
  quantityInStock?: number;
  reorderLevel?: number;
  sku?: string;
  unitPrice?: number;
}

/** Staff as every read returns it. */
export interface Staff {
  id: number;
  email: string;
  fullName: string;
  role: string;
  username: string;
}

/** The body that creates or updates Staff (PUT replaces every field). */
export interface StaffCreate {
  email: string;
  fullName: string;
  role: string;
  username: string;
  performedMovements?: number[] | null;
  products?: number[] | null;
  warehouses?: number[] | null;
}

/** Staff with its related records (GET /staff/?detailed=true). */
export interface StaffDetailed extends Staff {
  products: Product[];
  warehouses: Warehouse[];
  performedMovements: StockMovement[];
}

/** Filters of GET /staff/search/: text matches a substring, any other value exactly. */
export interface StaffSearch {
  email?: string;
  fullName?: string;
  role?: string;
  username?: string;
}

/** StockMovement as every read returns it. */
export interface StockMovement {
  id: number;
  date: string;
  direction: MovementDirection;
  quantity: number;
  reason: MovementReason;
  performedBy_id: number;
  product_id: number;
}

/** The body that creates or updates StockMovement (PUT replaces every field). */
export interface StockMovementCreate {
  date: string;
  direction: MovementDirection;
  quantity: number;
  reason: MovementReason;
  performedBy: number;
  product: number;
}

/** StockMovement with its related records (GET /stockmovement/?detailed=true). */
export interface StockMovementDetailed extends StockMovement {
  performedBy: Staff | null;
  product: Product | null;
}

/** Filters of GET /stockmovement/search/: text matches a substring, any other value exactly. */
export interface StockMovementSearch {
  quantity?: number;
}

/** Supplier as every read returns it. */
export interface Supplier {
  id: number;
  country: string;
  email: string;
  name: string;
}

/** The body that creates or updates Supplier (PUT replaces every field). */
export interface SupplierCreate {
  country: string;
  email: string;
  name: string;
  product?: number[] | null;
}

/** Supplier with its related records (GET /supplier/?detailed=true). */
export interface SupplierDetailed extends Supplier {
  product: Product[];
}

/** Filters of GET /supplier/search/: text matches a substring, any other value exactly. */
export interface SupplierSearch {
  country?: string;
  email?: string;
  name?: string;
}

/** Warehouse as every read returns it. */
export interface Warehouse {
  id: number;
  city: string;
  name: string;
}

/** The body that creates or updates Warehouse (PUT replaces every field). */
export interface WarehouseCreate {
  city: string;
  name: string;
  products?: number[] | null;
  managers?: number[] | null;
}

/** Warehouse with its related records (GET /warehouse/?detailed=true). */
export interface WarehouseDetailed extends Warehouse {
  managers: Staff[];
  products: Product[];
}

/** Filters of GET /warehouse/search/: text matches a substring, any other value exactly. */
export interface WarehouseSearch {
  city?: string;
  name?: string;
}
