---
name: cart-management
description: React 购物车状态管理：重复预防、localStorage 持久性、CartContext 模式。在构建或修复购物车、产品列表或与购物车相关的 UI 时使用。
description_en: "React shopping cart state management: duplication prevention, localStorage persistence, CartContext pattern. Use when building or fixing shopping carts, product lists, or shopping cart-related UI."
description_ar: "رد فعل إدارة حالة عربة التسوق: منع الازدواجية، واستمرارية التخزين المحلي، ونمط CartContext. يُستخدم عند إنشاء أو إصلاح عربات التسوق أو قوائم المنتجات أو واجهة المستخدم ذات الصلة بعربة التسوق."
description_ms: "Pengurusan keadaan troli beli-belah React: pencegahan penduaan, ketekalan localStorage, corak CartContext. Digunakan semasa membina atau membaiki troli, senarai produk atau UI berkaitan troli."
description_vi: "Quản lý trạng thái giỏ hàng React: ngăn trùng lặp, lưu trữ localStorage, mẫu CartContext. Sử dụng khi xây dựng hoặc sửa giỏ hàng, danh sách sản phẩm hoặc giao diện liên quan đến giỏ hàng."

---

# Cart Management Skill

Patterns for React cart state: duplicate prevention, persistence, context design.

## Duplicate Prevention

- Track product IDs in CartContext (separate state or derived from cartItems)
- Check `productIdsInCart.includes(item.id)` before add
- Centralize logic in context, not in ProductCard or child components

## Persistence (localStorage)

- Initialize cart state from `localStorage.getItem('cart')` on mount
- Persist on every add/remove: `localStorage.setItem('cart', JSON.stringify(cartItems))`
- Sync productIdsInCart if used: `localStorage.setItem('cart_ids', JSON.stringify(ids))`
- Prevents duplicates across sessions (refresh, new tab)

## CartContext Pattern

```tsx
const addToCart = (item: CartItem) => {
  if (!productIdsInCart.includes(item.id)) {
    setCartItems(prev => [...prev, item]);
    setProductIdsInCart(prev => [...prev, item.id]);
    localStorage.setItem('cart', JSON.stringify([...cartItems, item]));
  }
};
```

## Anti-Patterns

- Don't add to cart in useEffect on ProductCard mount (causes duplicates)
- Don't duplicate logic in multiple components – use context
- Add backend validation as fallback for data integrity

## Quantity Updates

For same-product quantity: use `cartItems.map()` to update item.quantity, don't create duplicate entries.
