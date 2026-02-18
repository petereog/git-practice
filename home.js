// Log page load
console.log("Home page loaded");

// Smooth scroll to sections
function scrollToSection(sectionId) {
    const section = document.getElementById(sectionId);
    if (section) {
        section.scrollIntoView({ behavior: 'smooth' });
    }
}

// Handle form submission
function handleFormSubmit(event) {
    event.preventDefault();
    const form = event.target;
    const name = form.querySelector('input[type="text"]').value;
    
    // Show confirmation message
    alert(`Thank you, ${name}! Your message has been sent successfully.`);
    
    // Reset form
    form.reset();
}

// Add scroll animation for elements
window.addEventListener('scroll', function() {
    const projectCards = document.querySelectorAll('.project-card');
    
    projectCards.forEach(card => {
        const rect = card.getBoundingClientRect();
        if (rect.top < window.innerHeight * 0.8) {
            card.style.opacity = '1';
        }
    });
});