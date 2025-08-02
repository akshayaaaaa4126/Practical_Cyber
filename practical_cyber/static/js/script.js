// Particle Effect
const particleContainer = document.createElement('div');
particleContainer.style.position = 'fixed';
particleContainer.style.top = '0';
particleContainer.style.left = '0';
particleContainer.style.width = '100%';
particleContainer.style.height = '100%';
particleContainer.style.pointerEvents = 'none';
particleContainer.style.zIndex = '0';
document.body.appendChild(particleContainer);

function createParticle() {
    const particle = document.createElement('div');
    particle.style.position = 'absolute';
    particle.style.width = '10px';
    particle.style.height = '10px';
    particle.style.backgroundColor = 'rgba(255, 255, 255, 0.5)';
    particle.style.borderRadius = '50%';
    particle.style.left = `${Math.random() * 100}vw`;
    particle.style.top = `${Math.random() * 100}vh`;
    particle.style.animation = `floatParticle ${Math.random() * 6 + 3}s infinite ease-in-out`;
    particleContainer.appendChild(particle);

    setTimeout(() => {
        particle.remove();
    }, 6000);
}

setInterval(createParticle, 300);

// Add CSS for particle animation
const style = document.createElement('style');
style.innerHTML = `
    @keyframes floatParticle {
        0% { transform: translateY(0) scale(1); opacity: 1; }
        100% { transform: translateY(-100vh) scale(0.5); opacity: 0; }
    }
`;
document.head.appendChild(style);
// Particle Effect
const particleContainer = document.createElement('div');
particleContainer.style.position = 'fixed';
particleContainer.style.top = '0';
particleContainer.style.left = '0';
particleContainer.style.width = '100%';
particleContainer.style.height = '100%';
particleContainer.style.pointerEvents = 'none';
particleContainer.style.zIndex = '0';
document.body.appendChild(particleContainer);

function createParticle() {
    const particle = document.createElement('div');
    particle.style.position = 'absolute';
    particle.style.width = '10px';
    particle.style.height = '10px';
    particle.style.backgroundColor = 'rgba(255, 255, 255, 0.3)';
    particle.style.borderRadius = '50%';
    particle.style.left = `${Math.random() * 100}vw`;
    particle.style.top = `${Math.random() * 100}vh`;
    particle.style.animation = `floatParticle ${Math.random() * 6 + 3}s infinite ease-in-out`;
    particleContainer.appendChild(particle);

    setTimeout(() => {
        particle.remove();
    }, 6000);
}

setInterval(createParticle, 300);

// Add CSS for particle animation
const style = document.createElement('style');
style.innerHTML = `
    @keyframes floatParticle {
        0% { transform: translateY(0) scale(1); opacity: 1; }
        100% { transform: translateY(-100vh) scale(0.5); opacity: 0; }
    }
`;
document.head.appendChild(style);