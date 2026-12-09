# Functional controls audit

| Control | Current behavior |
| --- | --- |
| Header, navigation and mega menus | Local links; click/hover menus open under the template header |
| Search | Desktop header and mobile menu submit to shop; shop field filters live |
| Shop filters and sorting | Category checkboxes, clear, featured/name/category sort; URL reflects state |
| Mobile filter drawer | Search, sort and categories are available in a modal drawer; close button, outside backdrop, Escape and focus return close it |
| Grid toggle | Switches between four and two columns |
| Favorites | Saves and removes pieces in browser storage; badge and Favorites page update |
| Cart | Add, quantity, remove, clear, drawer and cart page use browser storage |
| Checkout path | Quote request through Contact; no payment is collected |
| Account entry | Opens a local selection hub; no sign-in or server account exists |
| Enquiry form | Validates required fields, pre-fills product/cart/custom/upgrading context, then opens a prepared email draft |
| Phone, email, Instagram | Direct outbound links |

The mobile filter panel lowers the template's high-z-index sticky header while open so header controls cannot intercept panel interactions. The mobile navigation closes on Escape or link selection. No current product prices or stock are asserted. The email draft still requires the visitor to send it. A real checkout, account system or server-submitted form needs client-approved business rules and backend integration.
