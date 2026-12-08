// The typed client of the backend API, generated from the domain model "Class_Diagram".
// The backend generated with every HTTP method (as the web app generator does) serves exactly these
// routes; its api_contract.json and API.md describe them. Regenerating rewrites this file: put your
// own calls elsewhere.
//
// Every function returns the plain value: a record, an array of records, a count. The
// backend's wrappers (`{"task": ..., "tag_ids": [...]}`, `{"tags_count": ..., "tags": [...]}`,
// `{"params": {...}}`) never reach the caller. Every failure is thrown as one ApiError.
// Requests go through axios, so the app's axios defaults and interceptors apply to them.
//
// The names this file fixes start with "api"/"Api"/"API" and never end in "Api"; the objects
// generated per class end in "Api" (`taskApi`), so no class name can collide with them.
import axios from "axios";
import type * as T from "./types";

/** The backend's address (VITE_API_URL, without a trailing slash): the one place it is defined. */
export const API_BASE_URL: string = String(import.meta.env.VITE_API_URL || "http://localhost:8000").replace(/\/+$/, "");

/** GET /<class>/paginated/. */
export interface ApiPage<Item> {
  total: number;
  skip: number;
  limit: number;
  data: Item[];
}

/** POST /<class>/bulk/. */
export interface ApiBulkCreateResult<Id> {
  created_count: number;
  created_ids: Id[];
  message: string;
}

/** DELETE /<class>/bulk/. */
export interface ApiBulkDeleteResult<Id> {
  deleted_count: number;
  not_found: Id[];
  message: string;
}

/** What a method route returns: its result and anything it printed. */
export interface ApiMethodResult<Result> {
  result: Result;
  output: string | null;
}

/**
 * A failed request. `status` is the HTTP status (0 when the backend was not reached),
 * `message` what to show the user, `fields` the message per invalid body field (422),
 * `body` the response body as the backend sent it.
 */
export class ApiError extends Error {
  status: number;
  fields: Record<string, string>;
  body: unknown;

  constructor(status: number, message: string, fields: Record<string, string> = {}, body: unknown = null) {
    super(message);
    Object.setPrototypeOf(this, ApiError.prototype);
    this.name = "ApiError";
    this.status = status;
    this.fields = fields;
    this.body = body;
  }
}

const apiDescribe = (value: unknown): string => (typeof value === "string" ? value : JSON.stringify(value));

/** Every error body the backend sends: {error, message, detail}, FastAPI's 422 {detail: [...]}, plain text. */
const apiErrorFromResponse = (status: number, body: unknown): ApiError => {
  const data = (body && typeof body === "object" ? body : {}) as Record<string, any>;
  const detail = data.detail;
  if (Array.isArray(detail)) {
    const fields: Record<string, string> = {};
    const parts = detail.map((item: any) => {
      const field = Array.isArray(item?.loc) && item.loc.length ? String(item.loc[item.loc.length - 1]) : "field";
      fields[field] = String(item?.msg ?? "invalid");
      return `${field}: ${fields[field]}`;
    });
    return new ApiError(status, parts.join("; "), fields, body);
  }
  if (detail !== undefined && detail !== null && detail !== "") {
    const message = typeof detail === "object" && typeof detail.message === "string" ? detail.message : apiDescribe(detail);
    return new ApiError(status, message, {}, body);
  }
  if (typeof data.message === "string" && data.message) return new ApiError(status, data.message, {}, body);
  if (typeof body === "string" && body) return new ApiError(status, body, {}, body);
  return new ApiError(status, `Request failed with status ${status}`, {}, body);
};

/** A path joined to API_BASE_URL (an http(s) URL is kept as it is), with its query parameters. */
export const apiUrl = (path: string, query?: object): string => {
  const joined = /^https?:\/\//i.test(path) ? path : API_BASE_URL + (path.startsWith("/") ? path : `/${path}`);
  const params = Object.entries(query || {})
    .filter(([, value]) => value !== undefined && value !== null && value !== "")
    .map(([key, value]) => `${encodeURIComponent(key)}=${encodeURIComponent(String(value))}`);
  if (!params.length) return joined;
  return joined + (joined.includes("?") ? "&" : "?") + params.join("&");
};

/** One request to the backend: the response body, or an ApiError. */
export async function apiRequest<R>(method: string, path: string, options: { query?: object; body?: unknown } = {}): Promise<R> {
  try {
    const response = await axios.request<R>({ method, url: apiUrl(path, options.query), data: options.body });
    return response.data;
  } catch (err) {
    if (!axios.isAxiosError(err)) throw err;
    if (err.response) throw apiErrorFromResponse(err.response.status, err.response.data);
    throw new ApiError(0, "Network error. Please try again.", {}, err);
  }
}

const apiSegment = (value: string | number): string => encodeURIComponent(String(value));

/** The Product routes (/product/). */
export const productApi = {
  /** GET /product/ */
  list: (): Promise<T.Product[]> => apiRequest<T.Product[]>("GET", "/product/"),
  /** GET /product/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.ProductDetailed[]> =>
    apiRequest<T.ProductDetailed[]>("GET", "/product/", { query: { detailed: true } }),
  /** GET /product/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/product/count/")).count,
  /** GET /product/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.Product>> =>
    apiRequest<ApiPage<T.Product>>("GET", "/product/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /product/search/ */
  search: (filters: T.ProductSearch): Promise<T.Product[]> =>
    apiRequest<T.Product[]>("GET", "/product/search/", { query: filters }),
  /** GET /product/{product_id}/ */
  get: async (product_id: number): Promise<T.Product> =>
    (await apiRequest<{ product: T.Product }>("GET", `/product/${apiSegment(product_id)}/`)).product,
  /** POST /product/ */
  create: async (body: T.ProductCreate): Promise<T.Product> =>
    (await apiRequest<{ product: T.Product }>("POST", `/product/`, { body })).product,
  /** POST /product/bulk/ */
  bulkCreate: (items: T.ProductCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/product/bulk/", { body: items }),
  /** PUT /product/{product_id}/: replaces every field. */
  update: async (product_id: number, body: T.ProductCreate): Promise<T.Product> =>
    (await apiRequest<{ product: T.Product }>("PUT", `/product/${apiSegment(product_id)}/`, { body })).product,
  /** DELETE /product/{product_id}/: returns the deleted record. */
  delete: (product_id: number): Promise<T.Product> =>
    apiRequest<T.Product>("DELETE", `/product/${apiSegment(product_id)}/`),
  /** DELETE /product/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/product/bulk/", { body: ids }),
  relations: {
    managers: {
      /** GET /product/{product_id}/managers/: the related Staff records. */
      list: async (product_id: number): Promise<T.Staff[]> =>
        (await apiRequest<{ managers: T.Staff[] }>("GET", `/product/${apiSegment(product_id)}/managers/`)).managers,
      /** POST /product/{product_id}/managers/{staff_id}/ */
      add: async (product_id: number, staff_id: number): Promise<void> => {
        await apiRequest("POST", `/product/${apiSegment(product_id)}/managers/${apiSegment(staff_id)}/`);
      },
      /** DELETE /product/{product_id}/managers/{staff_id}/ */
      remove: async (product_id: number, staff_id: number): Promise<void> => {
        await apiRequest("DELETE", `/product/${apiSegment(product_id)}/managers/${apiSegment(staff_id)}/`);
      },
    },
    stockMovements: {
      /** GET /product/{product_id}/stockMovements/: the related StockMovement records. */
      list: async (product_id: number): Promise<T.StockMovement[]> =>
        (await apiRequest<{ stockMovements: T.StockMovement[] }>("GET", `/product/${apiSegment(product_id)}/stockMovements/`)).stockMovements,
    },
  },
};

/** The Staff routes (/staff/). */
export const staffApi = {
  /** GET /staff/ */
  list: (): Promise<T.Staff[]> => apiRequest<T.Staff[]>("GET", "/staff/"),
  /** GET /staff/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.StaffDetailed[]> =>
    apiRequest<T.StaffDetailed[]>("GET", "/staff/", { query: { detailed: true } }),
  /** GET /staff/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/staff/count/")).count,
  /** GET /staff/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.Staff>> =>
    apiRequest<ApiPage<T.Staff>>("GET", "/staff/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /staff/search/ */
  search: (filters: T.StaffSearch): Promise<T.Staff[]> =>
    apiRequest<T.Staff[]>("GET", "/staff/search/", { query: filters }),
  /** GET /staff/{staff_id}/ */
  get: async (staff_id: number): Promise<T.Staff> =>
    (await apiRequest<{ staff: T.Staff }>("GET", `/staff/${apiSegment(staff_id)}/`)).staff,
  /** POST /staff/ */
  create: async (body: T.StaffCreate): Promise<T.Staff> =>
    (await apiRequest<{ staff: T.Staff }>("POST", `/staff/`, { body })).staff,
  /** POST /staff/bulk/ */
  bulkCreate: (items: T.StaffCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/staff/bulk/", { body: items }),
  /** PUT /staff/{staff_id}/: replaces every field. */
  update: async (staff_id: number, body: T.StaffCreate): Promise<T.Staff> =>
    (await apiRequest<{ staff: T.Staff }>("PUT", `/staff/${apiSegment(staff_id)}/`, { body })).staff,
  /** DELETE /staff/{staff_id}/: returns the deleted record. */
  delete: (staff_id: number): Promise<T.Staff> =>
    apiRequest<T.Staff>("DELETE", `/staff/${apiSegment(staff_id)}/`),
  /** DELETE /staff/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/staff/bulk/", { body: ids }),
  relations: {
    products: {
      /** GET /staff/{staff_id}/products/: the related Product records. */
      list: async (staff_id: number): Promise<T.Product[]> =>
        (await apiRequest<{ products: T.Product[] }>("GET", `/staff/${apiSegment(staff_id)}/products/`)).products,
      /** POST /staff/{staff_id}/products/{product_id}/ */
      add: async (staff_id: number, product_id: number): Promise<void> => {
        await apiRequest("POST", `/staff/${apiSegment(staff_id)}/products/${apiSegment(product_id)}/`);
      },
      /** DELETE /staff/{staff_id}/products/{product_id}/ */
      remove: async (staff_id: number, product_id: number): Promise<void> => {
        await apiRequest("DELETE", `/staff/${apiSegment(staff_id)}/products/${apiSegment(product_id)}/`);
      },
    },
    warehouses: {
      /** GET /staff/{staff_id}/warehouses/: the related Warehouse records. */
      list: async (staff_id: number): Promise<T.Warehouse[]> =>
        (await apiRequest<{ warehouses: T.Warehouse[] }>("GET", `/staff/${apiSegment(staff_id)}/warehouses/`)).warehouses,
      /** POST /staff/{staff_id}/warehouses/{warehouse_id}/ */
      add: async (staff_id: number, warehouse_id: number): Promise<void> => {
        await apiRequest("POST", `/staff/${apiSegment(staff_id)}/warehouses/${apiSegment(warehouse_id)}/`);
      },
      /** DELETE /staff/{staff_id}/warehouses/{warehouse_id}/ */
      remove: async (staff_id: number, warehouse_id: number): Promise<void> => {
        await apiRequest("DELETE", `/staff/${apiSegment(staff_id)}/warehouses/${apiSegment(warehouse_id)}/`);
      },
    },
    performedMovements: {
      /** GET /staff/{staff_id}/performedMovements/: the related StockMovement records. */
      list: async (staff_id: number): Promise<T.StockMovement[]> =>
        (await apiRequest<{ performedMovements: T.StockMovement[] }>("GET", `/staff/${apiSegment(staff_id)}/performedMovements/`)).performedMovements,
    },
  },
};

/** The StockMovement routes (/stockmovement/). */
export const stockMovementApi = {
  /** GET /stockmovement/ */
  list: (): Promise<T.StockMovement[]> => apiRequest<T.StockMovement[]>("GET", "/stockmovement/"),
  /** GET /stockmovement/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.StockMovementDetailed[]> =>
    apiRequest<T.StockMovementDetailed[]>("GET", "/stockmovement/", { query: { detailed: true } }),
  /** GET /stockmovement/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/stockmovement/count/")).count,
  /** GET /stockmovement/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.StockMovement>> =>
    apiRequest<ApiPage<T.StockMovement>>("GET", "/stockmovement/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /stockmovement/search/ */
  search: (filters: T.StockMovementSearch): Promise<T.StockMovement[]> =>
    apiRequest<T.StockMovement[]>("GET", "/stockmovement/search/", { query: filters }),
  /** GET /stockmovement/{stockmovement_id}/ */
  get: async (stockmovement_id: number): Promise<T.StockMovement> =>
    (await apiRequest<{ stockmovement: T.StockMovement }>("GET", `/stockmovement/${apiSegment(stockmovement_id)}/`)).stockmovement,
  /** POST /stockmovement/ */
  create: async (body: T.StockMovementCreate): Promise<T.StockMovement> =>
    apiRequest<T.StockMovement>("POST", `/stockmovement/`, { body }),
  /** POST /stockmovement/bulk/ */
  bulkCreate: (items: T.StockMovementCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/stockmovement/bulk/", { body: items }),
  /** PUT /stockmovement/{stockmovement_id}/: replaces every field. */
  update: async (stockmovement_id: number, body: T.StockMovementCreate): Promise<T.StockMovement> =>
    apiRequest<T.StockMovement>("PUT", `/stockmovement/${apiSegment(stockmovement_id)}/`, { body }),
  /** DELETE /stockmovement/{stockmovement_id}/: returns the deleted record. */
  delete: (stockmovement_id: number): Promise<T.StockMovement> =>
    apiRequest<T.StockMovement>("DELETE", `/stockmovement/${apiSegment(stockmovement_id)}/`),
  /** DELETE /stockmovement/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/stockmovement/bulk/", { body: ids }),
};

/** The Supplier routes (/supplier/). */
export const supplierApi = {
  /** GET /supplier/ */
  list: (): Promise<T.Supplier[]> => apiRequest<T.Supplier[]>("GET", "/supplier/"),
  /** GET /supplier/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.SupplierDetailed[]> =>
    apiRequest<T.SupplierDetailed[]>("GET", "/supplier/", { query: { detailed: true } }),
  /** GET /supplier/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/supplier/count/")).count,
  /** GET /supplier/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.Supplier>> =>
    apiRequest<ApiPage<T.Supplier>>("GET", "/supplier/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /supplier/search/ */
  search: (filters: T.SupplierSearch): Promise<T.Supplier[]> =>
    apiRequest<T.Supplier[]>("GET", "/supplier/search/", { query: filters }),
  /** GET /supplier/{supplier_id}/ */
  get: async (supplier_id: number): Promise<T.Supplier> =>
    (await apiRequest<{ supplier: T.Supplier }>("GET", `/supplier/${apiSegment(supplier_id)}/`)).supplier,
  /** POST /supplier/ */
  create: async (body: T.SupplierCreate): Promise<T.Supplier> =>
    (await apiRequest<{ supplier: T.Supplier }>("POST", `/supplier/`, { body })).supplier,
  /** POST /supplier/bulk/ */
  bulkCreate: (items: T.SupplierCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/supplier/bulk/", { body: items }),
  /** PUT /supplier/{supplier_id}/: replaces every field. */
  update: async (supplier_id: number, body: T.SupplierCreate): Promise<T.Supplier> =>
    (await apiRequest<{ supplier: T.Supplier }>("PUT", `/supplier/${apiSegment(supplier_id)}/`, { body })).supplier,
  /** DELETE /supplier/{supplier_id}/: returns the deleted record. */
  delete: (supplier_id: number): Promise<T.Supplier> =>
    apiRequest<T.Supplier>("DELETE", `/supplier/${apiSegment(supplier_id)}/`),
  /** DELETE /supplier/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/supplier/bulk/", { body: ids }),
  relations: {
    product: {
      /** GET /supplier/{supplier_id}/product/: the related Product records. */
      list: async (supplier_id: number): Promise<T.Product[]> =>
        (await apiRequest<{ product: T.Product[] }>("GET", `/supplier/${apiSegment(supplier_id)}/product/`)).product,
    },
  },
};

/** The Warehouse routes (/warehouse/). */
export const warehouseApi = {
  /** GET /warehouse/ */
  list: (): Promise<T.Warehouse[]> => apiRequest<T.Warehouse[]>("GET", "/warehouse/"),
  /** GET /warehouse/?detailed=true: each record with its related records. */
  listDetailed: (): Promise<T.WarehouseDetailed[]> =>
    apiRequest<T.WarehouseDetailed[]>("GET", "/warehouse/", { query: { detailed: true } }),
  /** GET /warehouse/count/ */
  count: async (): Promise<number> => (await apiRequest<{ count: number }>("GET", "/warehouse/count/")).count,
  /** GET /warehouse/paginated/: `limit` records from `skip` on (defaults 0 and 100). */
  page: (query: { skip?: number; limit?: number } = {}): Promise<ApiPage<T.Warehouse>> =>
    apiRequest<ApiPage<T.Warehouse>>("GET", "/warehouse/paginated/", { query: { skip: query.skip, limit: query.limit } }),
  /** GET /warehouse/search/ */
  search: (filters: T.WarehouseSearch): Promise<T.Warehouse[]> =>
    apiRequest<T.Warehouse[]>("GET", "/warehouse/search/", { query: filters }),
  /** GET /warehouse/{warehouse_id}/ */
  get: async (warehouse_id: number): Promise<T.Warehouse> =>
    (await apiRequest<{ warehouse: T.Warehouse }>("GET", `/warehouse/${apiSegment(warehouse_id)}/`)).warehouse,
  /** POST /warehouse/ */
  create: async (body: T.WarehouseCreate): Promise<T.Warehouse> =>
    (await apiRequest<{ warehouse: T.Warehouse }>("POST", `/warehouse/`, { body })).warehouse,
  /** POST /warehouse/bulk/ */
  bulkCreate: (items: T.WarehouseCreate[]): Promise<ApiBulkCreateResult<number>> =>
    apiRequest<ApiBulkCreateResult<number>>("POST", "/warehouse/bulk/", { body: items }),
  /** PUT /warehouse/{warehouse_id}/: replaces every field. */
  update: async (warehouse_id: number, body: T.WarehouseCreate): Promise<T.Warehouse> =>
    (await apiRequest<{ warehouse: T.Warehouse }>("PUT", `/warehouse/${apiSegment(warehouse_id)}/`, { body })).warehouse,
  /** DELETE /warehouse/{warehouse_id}/: returns the deleted record. */
  delete: (warehouse_id: number): Promise<T.Warehouse> =>
    apiRequest<T.Warehouse>("DELETE", `/warehouse/${apiSegment(warehouse_id)}/`),
  /** DELETE /warehouse/bulk/ */
  bulkDelete: (ids: number[]): Promise<ApiBulkDeleteResult<number>> =>
    apiRequest<ApiBulkDeleteResult<number>>("DELETE", "/warehouse/bulk/", { body: ids }),
  relations: {
    managers: {
      /** GET /warehouse/{warehouse_id}/managers/: the related Staff records. */
      list: async (warehouse_id: number): Promise<T.Staff[]> =>
        (await apiRequest<{ managers: T.Staff[] }>("GET", `/warehouse/${apiSegment(warehouse_id)}/managers/`)).managers,
      /** POST /warehouse/{warehouse_id}/managers/{staff_id}/ */
      add: async (warehouse_id: number, staff_id: number): Promise<void> => {
        await apiRequest("POST", `/warehouse/${apiSegment(warehouse_id)}/managers/${apiSegment(staff_id)}/`);
      },
      /** DELETE /warehouse/{warehouse_id}/managers/{staff_id}/ */
      remove: async (warehouse_id: number, staff_id: number): Promise<void> => {
        await apiRequest("DELETE", `/warehouse/${apiSegment(warehouse_id)}/managers/${apiSegment(staff_id)}/`);
      },
    },
    products: {
      /** GET /warehouse/{warehouse_id}/products/: the related Product records. */
      list: async (warehouse_id: number): Promise<T.Product[]> =>
        (await apiRequest<{ products: T.Product[] }>("GET", `/warehouse/${apiSegment(warehouse_id)}/products/`)).products,
    },
  },
};

/** The routes every generated backend has. */
export const apiSystem = {
  /** GET / */
  root: (): Promise<{ name: string; version: string; status: string }> => apiRequest("GET", "/"),
  /** GET /health */
  health: (): Promise<{ status: string; timestamp: string; database: string }> => apiRequest("GET", "/health"),
  /** GET /statistics: `<class>_count` per class and `total_entities`. */
  statistics: (): Promise<Record<string, number>> => apiRequest("GET", "/statistics"),
};