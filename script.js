document.addEventListener('DOMContentLoaded', () => {
  // Mobile Menu
  const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
  const navLinks = document.querySelector('.nav-links');

  if (mobileMenuBtn && navLinks) {
    mobileMenuBtn.addEventListener('click', () => {
      navLinks.classList.toggle('active');
    });
  }

  // Unleash Carousel
  const carousel = document.getElementById('unleash-carousel');
  const prevBtn = document.getElementById('unleash-prev');
  const nextBtn = document.getElementById('unleash-next');

  if (carousel && prevBtn && nextBtn) {
    let currentPosition = 0;

    nextBtn.addEventListener('click', () => {
      const card = carousel.querySelector('.unleash-carousel-card');
      const cardWidth = card ? card.offsetWidth + 32 : 382;
      const maxScroll = (carousel.children.length * cardWidth) - carousel.parentElement.clientWidth;
      
      if (currentPosition < maxScroll) {
        currentPosition += cardWidth;
        if (currentPosition > maxScroll) currentPosition = maxScroll;
        carousel.style.transform = `translateX(-${currentPosition}px)`;
      }
    });

    prevBtn.addEventListener('click', () => {
      const card = carousel.querySelector('.unleash-carousel-card');
      const cardWidth = card ? card.offsetWidth + 32 : 382;
      
      if (currentPosition > 0) {
        currentPosition -= cardWidth;
        if (currentPosition < 0) currentPosition = 0;
        carousel.style.transform = `translateX(-${currentPosition}px)`;
      }
    });
  }

  // Scroll Animations (Intersection Observer)
  const observerOptions = {
    root: null,
    rootMargin: '0px',
    threshold: 0.15
  };

  const observer = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, observerOptions);

  document.querySelectorAll('.animate-on-scroll').forEach(el => {
    observer.observe(el);
  });
});
