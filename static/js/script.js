document.addEventListener("DOMContentLoaded", () => {
    // Event animation on click
    document.querySelectorAll('.event-item').forEach(item => {
      item.addEventListener('click', function () {
        this.classList.add('event-clicked');
        setTimeout(() => {
          this.classList.remove('event-clicked');
        }, 1000);
      });
    });
  
    // Scroll fade-in & overlay toggle
    window.addEventListener('scroll', function () {
      document.querySelectorAll('.fade-in-scroll').forEach(function (el) {
        const pos = el.getBoundingClientRect();
        if (pos.top <= window.innerHeight && pos.bottom >= 0) {
          el.classList.add('visible');
        }
      });
  
      const overlay = document.getElementById('overlay');
      if (overlay) {
        overlay.style.display = window.scrollY > 100 ? 'none' : 'flex';
      }
    });
  
    // Slideshow
    let slideIndex = 0;
    function showSlides() {
      const slides = document.getElementsByClassName("slide");
      for (let i = 0; i < slides.length; i++) {
        slides[i].style.display = "none";
      }
      slideIndex++;
      if (slideIndex > slides.length) { slideIndex = 1; }
      slides[slideIndex - 1].style.display = "block";
      setTimeout(showSlides, 4000);
    }
    showSlides();
  
    // Countdown Timer
    const countdown = () => {
      const festDate = new Date("2025-04-15T10:30:00").getTime();
      const now = new Date().getTime();
      const distance = festDate - now;
  
      const days = Math.floor(distance / (1000 * 60 * 60 * 24));
      const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));
      const minutes = Math.floor((distance % (1000 * 60 * 60)) / (1000 * 60));
      const seconds = Math.floor((distance % (1000 * 60)) / 1000);
  
      if (document.getElementById("days")) {
        document.getElementById("days").innerText = days;
        document.getElementById("hours").innerText = hours;
        document.getElementById("minutes").innerText = minutes;
        document.getElementById("seconds").innerText = seconds;
      }
  
      if (distance < 0 && document.getElementById("countdown")) {
        document.getElementById("countdown").innerHTML = "🎉 Fest Started!";
      }
    };
    setInterval(countdown, 1000);
  
    // Fade-in on scroll (again, in case there are extra fade-ins)
    const fadeElements = document.querySelectorAll(".fade-in-scroll");
    window.addEventListener("scroll", () => {
      fadeElements.forEach((el) => {
        const rect = el.getBoundingClientRect();
        if (rect.top <= window.innerHeight - 100) {
          el.classList.add("visible");
        }
      });
    });
  
    // Music Toggle
    const music = document.getElementById("background-music");
    const toggleBtn = document.getElementById("music-toggle");
    let isPlaying = false;
  
    if (toggleBtn && music) {
      toggleBtn.addEventListener("click", () => {
        if (isPlaying) {
          music.pause();
          toggleBtn.textContent = "Play Music";
        } else {
          music.play();
          toggleBtn.textContent = "Pause Music";
        }
        isPlaying = !isPlaying;
      });
    }
  });
  