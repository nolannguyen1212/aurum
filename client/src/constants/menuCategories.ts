export const MENU_CATEGORIES = [
  "From the Grill",
  "BBQ & Smoke",
  "Appetizers",
  "Main Courses",
  "Soups & Salads",
  "Desserts",
  "Beverages",
  "Combos & Set Menus",
] as const;

export const categoryPath = (category: string) => `/menu/category/${encodeURIComponent(category)}`;
