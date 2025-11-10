// ========================================
// Loading Screen
// ========================================
window.addEventListener('load', () => {
    const loading = document.getElementById('loading');

    // Loading animation with GSAP
    gsap.to('.loading-kanji', {
        duration: 1,
        opacity: 1,
        y: 0,
        ease: 'power3.out'
    });

    gsap.to('.loading-en', {
        duration: 1,
        opacity: 1,
        delay: 0.3,
        ease: 'power3.out'
    });

    // Hide loading screen after 2 seconds
    setTimeout(() => {
        loading.classList.add('hidden');

        // Trigger main visual animation
        animateMainVisual();
    }, 2000);
});

// ========================================
// Header Scroll Effect
// ========================================
const header = document.getElementById('header');
let lastScroll = 0;

window.addEventListener('scroll', () => {
    const currentScroll = window.pageYOffset;

    if (currentScroll > 100) {
        header.classList.add('scrolled');
    } else {
        header.classList.remove('scrolled');
    }

    lastScroll = currentScroll;
});

// ========================================
// Hamburger Menu
// ========================================
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');

hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('active');
    mobileMenu.classList.toggle('active');

    // Prevent body scroll when menu is open
    if (mobileMenu.classList.contains('active')) {
        document.body.style.overflow = 'hidden';
    } else {
        document.body.style.overflow = '';
    }
});

// Close menu when clicking on a link
const mobileNavLinks = document.querySelectorAll('.mobile-nav a');
mobileNavLinks.forEach(link => {
    link.addEventListener('click', () => {
        hamburger.classList.remove('active');
        mobileMenu.classList.remove('active');
        document.body.style.overflow = '';
    });
});

// ========================================
// Smooth Scroll
// ========================================
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));

        if (target) {
            const headerHeight = 80;
            const targetPosition = target.offsetTop - headerHeight;

            window.scrollTo({
                top: targetPosition,
                behavior: 'smooth'
            });
        }
    });
});

// ========================================
// Main Visual Animation
// ========================================
function animateMainVisual() {
    const mvImage = document.querySelector('.mv-image');
    const mvTitle = document.querySelector('.mv-title');
    const scrollIndicator = document.querySelector('.scroll-indicator');

    // Image zoom in effect
    gsap.fromTo(mvImage,
        {
            scale: 1.2,
            opacity: 0
        },
        {
            scale: 1,
            opacity: 1,
            duration: 2,
            ease: 'power3.out'
        }
    );

    // Title fade in
    gsap.fromTo('.mv-title-main',
        {
            opacity: 0,
            y: 50
        },
        {
            opacity: 1,
            y: 0,
            duration: 1.2,
            delay: 0.5,
            ease: 'power3.out'
        }
    );

    gsap.fromTo('.mv-title-sub',
        {
            opacity: 0,
            y: 30
        },
        {
            opacity: 1,
            y: 0,
            duration: 1.2,
            delay: 0.8,
            ease: 'power3.out'
        }
    );

    // Scroll indicator fade in
    gsap.fromTo(scrollIndicator,
        {
            opacity: 0,
            y: -20
        },
        {
            opacity: 1,
            y: 0,
            duration: 1,
            delay: 1.2,
            ease: 'power3.out'
        }
    );
}

// ========================================
// GSAP ScrollTrigger Animations
// ========================================
gsap.registerPlugin(ScrollTrigger);

// Fade in animation for sections
const fadeInElements = document.querySelectorAll('.section-header, .concept-text, .concept-image, .menu-item, .about-item, .owner-content, .interior-item, .reserve-method');

fadeInElements.forEach((element, index) => {
    gsap.fromTo(element,
        {
            opacity: 0,
            y: 50
        },
        {
            opacity: 1,
            y: 0,
            duration: 1,
            delay: index * 0.1,
            ease: 'power3.out',
            scrollTrigger: {
                trigger: element,
                start: 'top 95%',
                end: 'bottom 20%',
                toggleActions: 'play none none none'
            }
        }
    );
});

// Parallax effect for concept image
gsap.to('.concept-image img', {
    yPercent: 20,
    ease: 'none',
    scrollTrigger: {
        trigger: '.concept',
        start: 'top bottom',
        end: 'bottom top',
        scrub: true
    }
});

// Scale animation for menu items on hover
const menuItems = document.querySelectorAll('.menu-item');
menuItems.forEach(item => {
    item.addEventListener('mouseenter', () => {
        gsap.to(item.querySelector('.menu-image img'), {
            scale: 1.1,
            duration: 0.5,
            ease: 'power2.out'
        });
    });

    item.addEventListener('mouseleave', () => {
        gsap.to(item.querySelector('.menu-image img'), {
            scale: 1,
            duration: 0.5,
            ease: 'power2.out'
        });
    });
});

// About section image parallax
const aboutImages = document.querySelectorAll('.about-image img');
aboutImages.forEach(img => {
    gsap.to(img, {
        yPercent: 15,
        ease: 'none',
        scrollTrigger: {
            trigger: img.parentElement,
            start: 'top bottom',
            end: 'bottom top',
            scrub: true
        }
    });
});

// Interior gallery stagger animation
gsap.fromTo('.interior-item',
    {
        opacity: 0,
        scale: 0.8
    },
    {
        opacity: 1,
        scale: 1,
        duration: 0.8,
        stagger: 0.2,
        ease: 'power3.out',
        scrollTrigger: {
            trigger: '.interior-gallery',
            start: 'top 95%',
            toggleActions: 'play none none none'
        }
    }
);

// ========================================
// Cursor Effect (Optional Enhancement)
// ========================================
const cursor = document.createElement('div');
cursor.classList.add('custom-cursor');
document.body.appendChild(cursor);

let mouseX = 0;
let mouseY = 0;
let cursorX = 0;
let cursorY = 0;

document.addEventListener('mousemove', (e) => {
    mouseX = e.clientX;
    mouseY = e.clientY;
});

// Smooth cursor follow
function animateCursor() {
    const speed = 0.15;

    cursorX += (mouseX - cursorX) * speed;
    cursorY += (mouseY - cursorY) * speed;

    cursor.style.left = cursorX + 'px';
    cursor.style.top = cursorY + 'px';

    requestAnimationFrame(animateCursor);
}

animateCursor();

// Add hover effect to interactive elements
const interactiveElements = document.querySelectorAll('a, button, .menu-item');
interactiveElements.forEach(el => {
    el.addEventListener('mouseenter', () => {
        cursor.classList.add('cursor-hover');
    });

    el.addEventListener('mouseleave', () => {
        cursor.classList.remove('cursor-hover');
    });
});

// Add custom cursor styles
const cursorStyles = document.createElement('style');
cursorStyles.textContent = `
    .custom-cursor {
        position: fixed;
        width: 20px;
        height: 20px;
        border: 2px solid #d4af37;
        border-radius: 50%;
        pointer-events: none;
        z-index: 9999;
        transform: translate(-50%, -50%);
        transition: width 0.3s ease, height 0.3s ease, background-color 0.3s ease;
    }

    .custom-cursor.cursor-hover {
        width: 40px;
        height: 40px;
        background-color: rgba(212, 175, 55, 0.2);
    }

    @media screen and (max-width: 768px) {
        .custom-cursor {
            display: none;
        }
    }
`;
document.head.appendChild(cursorStyles);

// ========================================
// Intersection Observer for fade-in animations
// ========================================
const observerOptions = {
    threshold: 0.1,
    rootMargin: '0px 0px -100px 0px'
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('is-visible');
        }
    });
}, observerOptions);

// Observe all animated elements
const animatedElements = document.querySelectorAll('.section-header, .concept-content, .menu-item, .about-item, .owner-content, .interior-item, .reserve-method');
animatedElements.forEach(el => observer.observe(el));

// ========================================
// Image Lazy Loading
// ========================================
const images = document.querySelectorAll('img[src]');
const imageObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            const img = entry.target;
            img.classList.add('loaded');
            observer.unobserve(img);
        }
    });
});

images.forEach(img => imageObserver.observe(img));

// ========================================
// Scroll Progress Indicator
// ========================================
const progressBar = document.createElement('div');
progressBar.classList.add('scroll-progress');
document.body.appendChild(progressBar);

window.addEventListener('scroll', () => {
    const windowHeight = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    const scrolled = (window.pageYOffset / windowHeight) * 100;
    progressBar.style.width = scrolled + '%';
});

// Add scroll progress styles
const progressStyles = document.createElement('style');
progressStyles.textContent = `
    .scroll-progress {
        position: fixed;
        top: 0;
        left: 0;
        height: 3px;
        background: linear-gradient(90deg, #d4af37 0%, #e5c048 100%);
        z-index: 10001;
        transition: width 0.2s ease;
    }
`;
document.head.appendChild(progressStyles);

// ========================================
// Performance Optimization
// ========================================

// Throttle scroll events
function throttle(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Debounce resize events
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Optimize scroll performance
window.addEventListener('scroll', throttle(() => {
    // Scroll-based animations
}, 16));

// Optimize resize performance
window.addEventListener('resize', debounce(() => {
    // Resize-based calculations
    ScrollTrigger.refresh();
}, 250));

// ========================================
// Console Welcome Message
// ========================================
console.log('%c炎蔵 ENZŌ', 'font-size: 24px; font-weight: bold; color: #d4af37;');
console.log('%c至福の一枚、職人が選ぶ極上の黒毛和牛', 'font-size: 14px; color: #999;');
console.log('%cWebsite by Claude Code', 'font-size: 12px; color: #666; font-style: italic;');
