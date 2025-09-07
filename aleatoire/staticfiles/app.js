// For scrolling animations

const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
        console.log(entry)
        if (entry.isIntersecting) {
            entry.target.classList.add('show');
        } else {
            entry.target.classList.remove('show');
        }

    });
});


const hiddenElements = document.querySelectorAll('.invis');
hiddenElements.forEach((el) => observer.observe(el))


// For hero video
const videoElement = document.querySelector('.gifhov');

videoElement.play();

videoElement.addEventListener('mouseenter', () => {
    videoElement.pause();  
});

videoElement.addEventListener('mouseleave', () => {
    videoElement.play();  
});
