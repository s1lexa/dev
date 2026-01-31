// ============================================
// 📄 app/static/js/main.js
// Interactions, animations et fonctionnalités
// ============================================

(function() {
    'use strict';

    // === VARIABLES GLOBALES ===
    const body = document.body;
    const header = document.querySelector('.header');
    const mobileMenuToggle = document.querySelector('.mobile-menu-toggle');
    const navMenu = document.querySelector('.nav-menu');

    // === INITIALISATION ===
    document.addEventListener('DOMContentLoaded', function() {
        initMobileMenu();
        initSmoothScroll();
        initScrollAnimations();
        initFlashMessages();
        initHeaderScroll();
        initFormValidation();
        initImageLazyLoad();
    });

    // === MENU MOBILE ===
    function initMobileMenu() {
        if (!mobileMenuToggle || !navMenu) return;

        mobileMenuToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
            this.classList.toggle('active');

            // Animation du hamburger
            const spans = this.querySelectorAll('span');
            if (navMenu.classList.contains('active')) {
                spans[0].style.transform = 'rotate(45deg) translateY(8px)';
                spans[1].style.opacity = '0';
                spans[2].style.transform = 'rotate(-45deg) translateY(-8px)';
            } else {
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            }
        });

        // Fermer le menu au clic sur un lien
        const navLinks = navMenu.querySelectorAll('.nav-link');
        navLinks.forEach(link => {
            link.addEventListener('click', () => {
                navMenu.classList.remove('active');
                mobileMenuToggle.classList.remove('active');
                const spans = mobileMenuToggle.querySelectorAll('span');
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            });
        });

        // Fermer le menu au clic en dehors
        document.addEventListener('click', function(e) {
            if (!navMenu.contains(e.target) && !mobileMenuToggle.contains(e.target)) {
                navMenu.classList.remove('active');
                mobileMenuToggle.classList.remove('active');
                const spans = mobileMenuToggle.querySelectorAll('span');
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            }
        });
    }

    // === SMOOTH SCROLL ===
    function initSmoothScroll() {
        document.querySelectorAll('a[href^="#"]').forEach(anchor => {
            anchor.addEventListener('click', function(e) {
                const href = this.getAttribute('href');
                if (href === '#') return;

                e.preventDefault();
                const target = document.querySelector(href);

                if (target) {
                    const headerOffset = 80;
                    const elementPosition = target.getBoundingClientRect().top;
                    const offsetPosition = elementPosition + window.pageYOffset - headerOffset;

                    window.scrollTo({
                        top: offsetPosition,
                        behavior: 'smooth'
                    });
                }
            });
        });
    }

    // === ANIMATIONS AU SCROLL ===
    function initScrollAnimations() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };

        const observer = new IntersectionObserver(function(entries) {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('animate-in');
                    // Ne plus observer une fois animé (pour la performance)
                    observer.unobserve(entry.target);
                }
            });
        }, observerOptions);

        // Observer les éléments à animer
        const animatedElements = document.querySelectorAll(
            '.card, .feature-box, .section-header, .info-box, .contact-item'
        );

        animatedElements.forEach(el => {
            el.style.opacity = '0';
            el.style.transform = 'translateY(30px)';
            el.style.transition = 'opacity 0.6s ease-out, transform 0.6s ease-out';
            observer.observe(el);
        });

        // Ajouter la classe pour l'animation
        const style = document.createElement('style');
        style.textContent = `
            .animate-in {
                opacity: 1 !important;
                transform: translateY(0) !important;
            }
        `;
        document.head.appendChild(style);
    }

    // === HEADER AU SCROLL ===
    function initHeaderScroll() {
        if (!header) return;

        let lastScroll = 0;
        let ticking = false;

        window.addEventListener('scroll', function() {
            if (!ticking) {
                window.requestAnimationFrame(function() {
                    const currentScroll = window.pageYOffset;

                    if (currentScroll > 100) {
                        header.style.boxShadow = '0 4px 20px rgba(74, 124, 89, 0.15)';
                        header.style.padding = '0.5rem 0';
                    } else {
                        header.style.boxShadow = '0 2px 8px rgba(74, 124, 89, 0.08)';
                        header.style.padding = '1rem 0';
                    }

                    // Cacher/afficher le header en fonction de la direction du scroll
                    if (currentScroll > lastScroll && currentScroll > 300) {
                        header.style.transform = 'translateY(-100%)';
                    } else {
                        header.style.transform = 'translateY(0)';
                    }

                    lastScroll = currentScroll;
                    ticking = false;
                });

                ticking = true;
            }
        });
    }

    // === FLASH MESSAGES ===
    function initFlashMessages() {
        const flashMessages = document.querySelectorAll('.flash');

        flashMessages.forEach(flash => {
            // Auto-dismiss après 5 secondes
            setTimeout(() => {
                dismissFlash(flash);
            }, 5000);

            // Bouton de fermeture
            const closeBtn = flash.querySelector('.flash-close');
            if (closeBtn) {
                closeBtn.addEventListener('click', () => {
                    dismissFlash(flash);
                });
            }
        });
    }

    function dismissFlash(flashElement) {
        flashElement.style.animation = 'slideOutRight 0.4s ease-out forwards';
        setTimeout(() => {
            flashElement.remove();
        }, 400);
    }

    // Ajouter l'animation de sortie
    const style = document.createElement('style');
    style.textContent = `
        @keyframes slideOutRight {
            to {
                transform: translateX(500px);
                opacity: 0;
            }
        }
    `;
    document.head.appendChild(style);

    // === VALIDATION FORMULAIRE ===
    function initFormValidation() {
        const contactForm = document.querySelector('.contact-form');
        if (!contactForm) return;

        contactForm.addEventListener('submit', function(e) {
            const nom = this.querySelector('#nom');
            const email = this.querySelector('#email');
            const message = this.querySelector('#message');

            let isValid = true;

            // Réinitialiser les erreurs
            removeErrors(this);

            // Validation du nom
            if (!nom.value.trim()) {
                showError(nom, 'Le nom est obligatoire');
                isValid = false;
            } else if (nom.value.trim().length < 2) {
                showError(nom, 'Le nom doit contenir au moins 2 caractères');
                isValid = false;
            }

            // Validation de l'email
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!email.value.trim()) {
                showError(email, 'L\'email est obligatoire');
                isValid = false;
            } else if (!emailRegex.test(email.value)) {
                showError(email, 'L\'email n\'est pas valide');
                isValid = false;
            }

            // Validation du message
            if (!message.value.trim()) {
                showError(message, 'Le message est obligatoire');
                isValid = false;
            } else if (message.value.trim().length < 10) {
                showError(message, 'Le message doit contenir au moins 10 caractères');
                isValid = false;
            }

            if (!isValid) {
                e.preventDefault();
            }
        });

        // Validation en temps réel
        const inputs = contactForm.querySelectorAll('.form-control');
        inputs.forEach(input => {
            input.addEventListener('blur', function() {
                validateField(this);
            });

            input.addEventListener('input', function() {
                if (this.classList.contains('error')) {
                    validateField(this);
                }
            });
        });
    }

    function validateField(field) {
        const value = field.value.trim();
        removeError(field);

        if (field.hasAttribute('required') && !value) {
            showError(field, 'Ce champ est obligatoire');
            return false;
        }

        if (field.type === 'email' && value) {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(value)) {
                showError(field, 'L\'email n\'est pas valide');
                return false;
            }
        }

        return true;
    }

    function showError(field, message) {
        field.classList.add('error');
        field.style.borderColor = '#E74C3C';

        // Ajouter le message d'erreur
        const errorDiv = document.createElement('div');
        errorDiv.className = 'error-message';
        errorDiv.style.color = '#E74C3C';
        errorDiv.style.fontSize = '0.875rem';
        errorDiv.style.marginTop = '0.25rem';
        errorDiv.textContent = message;

        field.parentElement.appendChild(errorDiv);
    }

    function removeError(field) {
        field.classList.remove('error');
        field.style.borderColor = '';

        const errorMessage = field.parentElement.querySelector('.error-message');
        if (errorMessage) {
            errorMessage.remove();
        }
    }

    function removeErrors(form) {
        const errorFields = form.querySelectorAll('.error');
        errorFields.forEach(field => {
            removeError(field);
        });
    }

    // === LAZY LOADING IMAGES ===
    function initImageLazyLoad() {
        if ('IntersectionObserver' in window) {
            const imageObserver = new IntersectionObserver((entries, observer) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        const img = entry.target;
                        img.src = img.dataset.src || img.src;
                        img.classList.add('loaded');
                        observer.unobserve(img);
                    }
                });
            });

            const images = document.querySelectorAll('images[data-src]');
            images.forEach(img => imageObserver.observe(img));
        }
    }

    // === UTILITAIRES ===
    // Fonction pour créer des notifications personnalisées
    window.showNotification = function(message, type = 'success') {
        const notification = document.createElement('div');
        notification.className = `flash flash-${type}`;
        notification.innerHTML = `
            ${message}
            <button class="flash-close">&times;</button>
        `;

        let container = document.querySelector('.flash-container');
        if (!container) {
            container = document.createElement('div');
            container.className = 'flash-container';
            document.body.appendChild(container);
        }

        container.appendChild(notification);

        // Auto-dismiss
        setTimeout(() => {
            dismissFlash(notification);
        }, 5000);

        // Bouton fermeture
        notification.querySelector('.flash-close').addEventListener('click', () => {
            dismissFlash(notification);
        });
    };

    // Fonction pour scroller vers le haut
    window.scrollToTop = function() {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    };

    // === BOUTON RETOUR EN HAUT ===
    // Créer le bouton
    const scrollTopBtn = document.createElement('button');
    scrollTopBtn.className = 'scroll-top-btn';
    scrollTopBtn.innerHTML = '↑';
    scrollTopBtn.setAttribute('aria-label', 'Retour en haut');
    document.body.appendChild(scrollTopBtn);

    // Styles du bouton
    const btnStyle = document.createElement('style');
    btnStyle.textContent = `
        .scroll-top-btn {
            position: fixed;
            bottom: 30px;
            right: 30px;
            width: 50px;
            height: 50px;
            background-color: var(--primary);
            color: white;
            border: none;
            border-radius: 50%;
            font-size: 1.5rem;
            cursor: pointer;
            opacity: 0;
            visibility: hidden;
            transition: all 0.3s ease;
            box-shadow: 0 4px 12px rgba(74, 124, 89, 0.3);
            z-index: 999;
        }
        
        .scroll-top-btn.visible {
            opacity: 1;
            visibility: visible;
        }
        
        .scroll-top-btn:hover {
            background-color: var(--primary-dark);
            transform: translateY(-3px);
            box-shadow: 0 6px 20px rgba(74, 124, 89, 0.4);
        }
        
        @media (max-width: 768px) {
            .scroll-top-btn {
                bottom: 20px;
                right: 20px;
                width: 45px;
                height: 45px;
            }
        }
    `;
    document.head.appendChild(btnStyle);

    // Afficher/masquer le bouton selon le scroll
    window.addEventListener('scroll', () => {
        if (window.pageYOffset > 300) {
            scrollTopBtn.classList.add('visible');
        } else {
            scrollTopBtn.classList.remove('visible');
        }
    });

    // Action du bouton
    scrollTopBtn.addEventListener('click', scrollToTop);

    // === PERFORMANCE ===
    // Précharger les images importantes
    window.addEventListener('load', function() {
        const preloadImages = document.querySelectorAll('images[data-preload]');
        preloadImages.forEach(img => {
            const highResSrc = img.dataset.preload;
            const highResImg = new Image();
            highResImg.src = highResSrc;
            highResImg.onload = function() {
                img.src = highResSrc;
            };
        });
    });

    // === ACCESSIBILITÉ ===
    // Améliorer la navigation au clavier
    document.addEventListener('keydown', function(e) {
        // Échap pour fermer le menu mobile
        if (e.key === 'Escape' && navMenu && navMenu.classList.contains('active')) {
            navMenu.classList.remove('active');
            if (mobileMenuToggle) {
                mobileMenuToggle.classList.remove('active');
                const spans = mobileMenuToggle.querySelectorAll('span');
                spans[0].style.transform = 'none';
                spans[1].style.opacity = '1';
                spans[2].style.transform = 'none';
            }
        }
    });

    // === CONSOLE INFO ===
    console.log('%c🌿 Centre de Kinésiologie Granville', 'color: #4A7C59; font-size: 16px; font-weight: bold;');
    console.log('%cSite développé avec Flask & JavaScript vanilla', 'color: #6B9E7A; font-size: 12px;');

})();