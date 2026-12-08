// 1. HERO SLIDER LOGIC
let currentSlide = 0;
const slides = document.querySelectorAll('.hero-slide');

function nextSlide() {
    slides[currentSlide].classList.remove('active');
    currentSlide = (currentSlide + 1) % slides.length;
    slides[currentSlide].classList.add('active');
}
setInterval(nextSlide, 3500); 

// 2. PRODUCTS DATA
const products = [
    { id: 1, name: "Black Mustard Oil (1L)", price: 180, desc: "Cold pressed Kacchi Ghani.", image: "https://picsum.photos/400/300?random=1" },
    { id: 2, name: "Yellow Mustard Oil (1L)", price: 210, desc: "Premium organic yellow mustard.", image: "https://picsum.photos/400/300?random=2" },
    { id: 3, name: "Mustard Oil (5 Litre Can)", price: 850, desc: "Family pack, perfect for monthly use.", image: "https://picsum.photos/400/300?random=3" },
    { id: 4, name: "Pure Cow Ghee (500ml)", price: 450, desc: "A2 Cow Ghee, natural and pure.", image: "https://picsum.photos/400/300?random=4" },
    { id: 5, name: "Turmeric Powder (250g)", price: 90, desc: "High curcumin haldi powder.", image: "https://picsum.photos/400/300?random=5" },
    { id: 6, name: "Coriander Powder (250g)", price: 80, desc: "Freshly grounded dhaniya.", image: "https://picsum.photos/400/300?random=6" }
];

let cart = [];

// 3. DISPLAY PRODUCTS
function displayProducts(productArray) {
    const grid = document.getElementById("productGrid");
    grid.innerHTML = "";
    productArray.forEach(product => {
        grid.innerHTML += `
            <div class="product-card">
                <img src="${product.image}" alt="${product.name}">
                <h3 style="font-family: 'Georgia', serif; color: var(--green); font-size: 20px;">${product.name}</h3>
                <p class="product-desc">${product.desc}</p>
                <div class="product-price">₹${product.price}</div>
                <button class="add-to-cart-btn" onclick="addToCart(${product.id}, '${product.name}', ${product.price}, event)">
                    Add to Cart
                </button>
            </div>
        `;
    });
}
// Jab page load ho tab products dikhane ke liye
displayProducts(products);

// 4. SEARCH LOGIC
function searchProducts() {
    const query = document.getElementById("searchInput").value.toLowerCase();
    const filtered = products.filter(p => p.name.toLowerCase().includes(query));
    displayProducts(filtered);
}

// 5. CART LOGIC
function addToCart(id, name, price, event) {
    const existing = cart.find(item => item.id === id);
    if (existing) { 
        existing.qty += 1; 
    } else { 
        cart.push({ id, name, price, qty: 1 }); 
    }
    
    updateCartUI();
    
    // Button par "Added" dikhane ka animation
    const btn = event.target;
    btn.innerHTML = "<i class='fas fa-check'></i> Added";
    btn.style.background = "var(--green)";
    btn.style.color = "white";
    setTimeout(() => {
        btn.innerHTML = "Add to Cart";
        btn.style.background = "var(--cream)";
        btn.style.color = "var(--green)";
    }, 1000);
}

function updateCartUI() {
    document.getElementById("cartCount").innerText = cart.length;
    const list = document.getElementById("cartItemsList");
    const totalEl = document.getElementById("cartTotal");
    list.innerHTML = ""; 
    let total = 0;

    if(cart.length === 0) {
        list.innerHTML = "<p style='color: grey;'>Cart is empty!</p>";
        totalEl.innerText = "Total: ₹0"; 
        return;
    }

    cart.forEach(item => {
        let itemTotal = item.price * item.qty;
        total += itemTotal;
        list.innerHTML += `
            <div class="cart-item">
                <div><b>${item.name}</b> <br> ₹${item.price} x ${item.qty}</div>
                <div>₹${itemTotal}</div>
            </div>
        `;
    });
    totalEl.innerText = `Total: ₹${total}`;
}

// Sidebar Cart ko Open/Close karne ke liye
function toggleCart() { 
    document.getElementById("cartModal").classList.toggle("open"); 
}

// 6. WHATSAPP LOGIC
function placeOrderWhatsApp() {
    const name = document.getElementById("customerName").value;
    const address = document.getElementById("customerAddress").value;

    if (cart.length === 0) return alert("Please add items to cart!");
    if (!name || !address) return alert("Please enter name and address.");

    let msg = `*New Order: Munshi Products*%0A-----------------%0A*Name:* ${name}%0A*Address:* ${address}%0A-----------------%0A*Items:*%0A`;
    let total = 0;
    
    cart.forEach(item => {
        msg += `▪ ${item.name} (x${item.qty}) - ₹${item.price * item.qty}%0A`;
        total += (item.price * item.qty);
    });
    
    msg += `-----------------%0A*Total Payable: ₹${total}*`;

    // Yahan apna 10-digit number dalein (bina space ya + ke, '91' lagakar)
    const myWhatsAppNumber =  +919717426148;   //jo owner hai uska number laga 
    
    window.open(`https://wa.me/${myWhatsAppNumber}?text=${msg}`, '_blank');
}