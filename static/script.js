// 1. Unified function to get fresh cart data from storage
function getCartData() {
    return JSON.parse(localStorage.getItem('myCart')) || [];
}

// 2. Add to Cart Function
function addToCart(name, price, event) {
    let currentCart = getCartData(); 
    currentCart.push({ name: name, price: price });
    localStorage.setItem('myCart', JSON.stringify(currentCart));
    
    let btn = event.target;
    let originalText = btn.innerText;
    btn.innerText = "ADDED! ✅";
    btn.style.backgroundColor = "#27ae60"; 
    
    updateCartCount();

    setTimeout(() => {
        btn.innerText = originalText;
        btn.style.backgroundColor = "#f68b1e";
    }, 1500);
}

// 3. The Glitch Killer
function updateCartCount() {
    const countSpan = document.getElementById('cart-count');
    if (countSpan) {
        const currentItems = getCartData();
        countSpan.innerText = currentItems.length;
    }
}

// 4. Secret Sauce for Cross-Tab Sync
window.addEventListener('storage', (event) => {
    if (event.key === 'myCart') {
        updateCartCount();
        if (typeof displayCart === "function") displayCart();
    }
});

document.addEventListener('DOMContentLoaded', updateCartCount);

// 5. Corrected Search Logic
function searchGadgets() {
    let input = document.getElementById('gadgetSearch').value.toLowerCase();
    let cards = document.getElementsByClassName('product-card');
    let title = document.getElementById('sectionTitle');
    
    if(title) {
        title.innerText = input.length > 0 ? "Results for: " + input : "Our Latest Gadgets";
    }

    for (let i = 0; i < cards.length; i++) {
        let titleEl = cards[i].getElementsByTagName('h3')[0]; 
        let brandEl = cards[i].getElementsByClassName('brand-tag')[0]; 

        if (titleEl && brandEl) {
            let name = titleEl.innerText.toLowerCase();
            let brand = brandEl.innerText.toLowerCase();
            cards[i].style.display = (name.includes(input) || brand.includes(input)) ? "block" : "none";
        }
    }
}
