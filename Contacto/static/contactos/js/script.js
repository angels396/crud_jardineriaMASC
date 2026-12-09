const header = document.querySelector('header');

window.addEventListener('scroll', function () {
    header.classList.toggle('sticky', window.scrollY > 60);
});

const imagenes = [
    STATIC_URL + 'img/planta1.jpg' ,
    STATIC_URL + 'img/planta2.jpg' ,
    STATIC_URL + 'img/planta3.jpg' ,
    STATIC_URL + 'img/planta4.jpg' 
]

const heroSection = document.querySelector('.hero');
const intervalo = 5000;
let indiceImagen = 0;

function cambiarImagen() {
    heroSection.style.backgroundImage = `linear-gradient(to left,
    rgba(137,41,73,0.6),
    rgba(67,106,172,0.6),
    rgba(67,183,184,0.6)), url(${imagenes[indiceImagen]})`;
    indiceImagen = (indiceImagen + 1) % imagenes.length;
}
setInterval(cambiarImagen, intervalo);

//muestra el menu en pantallas pequeñas
let menu = document.querySelector('#menu-icon');
let navbar = document.querySelector('.menu');

menu.onclick = () => {
    navbar.classList.toggle('open');
};

var typed = new Typed('#typed', {
    strings:['Cuida una creacion inocente y pura', 
        'Haz que tu vida tenga peonias', 
        'Nuestro labor es serte feliz', 
        'Una mision y color verde intenso para ti'],
    typeSpeed: 50,
    backSpeed: 50,
    loop: true,
    cursorChar: ""
})

const swiper = new Swiper('.swiper', {
  // Optional parameters
  direction: 'horizontal',
  loop: true,

  // If we need pagination
  pagination: {
    el: '.swiper-pagination',
  },

  // Navigation arrows
  navigation: {
    nextEl: '.swiper-button-next',
    prevEl: '.swiper-button-prev',
  },

  // And if we need scrollbar
  scrollbar: {
    el: '.swiper-scrollbar',
  },
});