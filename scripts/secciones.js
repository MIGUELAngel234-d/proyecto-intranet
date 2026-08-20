
//correcion para blindarlo
// Detecta scroll en la ventana
window.addEventListener("scroll", () => {
    const header = document.querySelector("header"); // Selecciona header

    //validamos si la pagina si tiene header ,entonces hacemos el efecto
    if (header) {
        if (window.scrollY > 50) { // Verifica desplazamiento vertical
            header.classList.add("scrolled"); // Agrega clase al bajar
        } else {
            header.classList.remove("scrolled"); // Quita clase al subir
        }

    } 
    
});


// ==========================================
//modo administrador botones globales
// ==========================================
document.addEventListener("DOMContentLoaded", () => {
    //Si la cookie existe, dibujamos el menu flotante
    if (document.cookie.includes("admin_uami=true")) {
        
        //Creamos una caja contenedora para mantener los dos botones juntos
        const adminNav = document.createElement("div");
        adminNav.style.cssText = "position: fixed; bottom: 30px; right: 30px; display: flex; gap: 15px; z-index: 9999; font-family: 'Outfit', sans-serif;";

        //Boton de ir al Dashboard
        const btnPanel = document.createElement("a");
        //aseguramos la ruta absoluta desde la raiz
        btnPanel.href = "/cgi-bin/dashboard.py"; 
        btnPanel.innerHTML = "🛡️ Panel Admin";
        btnPanel.style.cssText = "background: linear-gradient(135deg, #2d6a4f, #52b788); color: white; padding: 12px 24px; border-radius: 50px; text-decoration: none; font-weight: bold; box-shadow: 0 5px 15px rgba(0,0,0,0.5); transition: transform 0.3s;";
        
        //boton de Cerrar Sesion
        const btnCerrar = document.createElement("a");
        btnCerrar.href = "#";
        btnCerrar.innerHTML = "🚪 Salir";
        btnCerrar.style.cssText = "background: #e63946; color: white; padding: 12px 24px; border-radius: 50px; text-decoration: none; font-weight: bold; box-shadow: 0 5px 15px rgba(0,0,0,0.5); cursor: pointer; transition: transform 0.3s;";

        //logica de confirmacion para salir
        btnCerrar.addEventListener("click", (e) => {
            e.preventDefault();
            // confirmacion para salir 
            const seguro = confirm("¿Estás seguro de que deseas cerrar sesión?");
            
            if (seguro) {
                //destruimos la cookie
                document.cookie = "admin_uami=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";
                //redirigimos al inicio de forma absoluta
                window.location.href = "/index.html";
            }
        });

        //metemos los botones a la caja, y la caja a la pagina
        adminNav.appendChild(btnPanel);
        adminNav.appendChild(btnCerrar);
        document.body.appendChild(adminNav);
    }

});
// Ejecuta cuando DOM está listo
document.addEventListener('DOMContentLoaded', () => {
    
    const menuToggle = document.getElementById('mobile-menu'); // Botón menú móvil
    const navMenu = document.getElementById('nav_menu'); // Menú navegación

    if (menuToggle && navMenu) { // Verifica existencia de los elementos
        menuToggle.addEventListener('click', () => {
            navMenu.classList.toggle('active'); // Muestra/oculta menú
            menuToggle.classList.toggle('active');
        });
    }

    const dropbtn = document.querySelector('.dropbtn'); // Botón dropdown
    const dropdown = document.querySelector('.dropdown'); // Contenedor dropdown
    const dropdownContent = document.querySelector('.dropdown-content'); // Contenido dropdown

    if (dropbtn && dropdownContent) { // Verifica elementos dropdown
        dropbtn.addEventListener('click', (e) => {
            e.preventDefault(); // Evita comportamiento enlace
            e.stopPropagation(); // Detiene propagación evento

            dropdownContent.classList.toggle('show'); // Muestra/oculta el contenido
            dropdown.classList.toggle('open'); // Activa estado abierto
        });
    }

    // Detecta click en ventana
    window.addEventListener('click', (e) => {
        if (dropdownContent && !dropdown.contains(e.target)) {
            dropdownContent.classList.remove('show'); // Oculta el contenido
            dropdown.classList.remove('open'); // Cierra dropdown
        }
    });
});
// ==========================================
// ATAJO SECRETO PARA ADMINISTRADORES
// ==========================================
document.addEventListener('keydown', (event) => {
    //si el usuario presiona Ctrl + Shift + L al mismo tiempo
    if (event.ctrlKey && event.shiftKey && (event.key === 'L' || event.key === 'l')) {
        event.preventDefault(); // Evita que el navegador haga otra cosa
        window.location.href = '../vistas/login.html';
    }
});

// ==========================================
// ACCESO ADMINISTRADOR: MODO CELULAR (5 Toques en el logo)
// ==========================================
let contadorToques = 0;
let temporizadorToques;

// Le ponemos el "oído" a toda la página web
document.addEventListener("click", (evento) => {
    
    // Verificamos si exactamente lo que el usuario tocó tiene la clase 'logo-img'
    if (evento.target && evento.target.classList.contains("logo-img")) {
        contadorToques++;

        // Si es el primer toque, iniciamos el reloj de 3 segundos
        if (contadorToques === 1) {
            temporizadorToques = setTimeout(() => {
                contadorToques = 0; // Se acabó el tiempo, reiniciamos
            }, 3000);
        }

        // Si logró hacer los 5 toques rápidos...
        if (contadorToques === 5) {
            clearTimeout(temporizadorToques); // Apagamos el reloj
            contadorToques = 0; // Reiniciamos por si acaso
            
            // Calculamos la ruta base de forma independiente y segura
            let rutaCalculada = "";
            const scriptActual = document.querySelector('script[src*="secciones.js"]');
            if (scriptActual) {
                rutaCalculada = scriptActual.getAttribute("src").replace('scripts/secciones.js', '');
            } else {
                rutaCalculada = "../"; // Respaldo
            }
            
            // ¡Vámonos al login!
            window.location.href = rutaCalculada + "vistas/login.html"; 
        }
    }
});

//TABS: ¿Qué es una intranet?
function switchTab(id, boton) {

    // Quita "active" de todos los botones
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });

    // Quita "active" de todos los paneles
    document.querySelectorAll('.tab-panel').forEach(panel => {
        panel.classList.remove('active');
    });

    // Pone "active" al botón que se clickeó
    boton.classList.add('active');

    // Pone "active" al panel correspondiente
    document.getElementById('tab-' + id).classList.add('active');
}


// MODAL: Leer más
const datosModal = {
    mesh: {
        badge: '<span class="badge badge-redes">RED MESH</span>',
        titulo: 'Redes Mesh Comunitarias',
        imagen: '../recursos/imagenes/galeria/redMesh.png',
        texto: 'Una red mesh distribuye la conectividad entre múltiples nodos que funcionan como repetidores entre sí. Si uno falla, el tráfico se redirige automáticamente por otros caminos, haciendo la red resiliente. No depende de un punto central de acceso, ideal para comunidades rurales y entornos con diferentes necesidades de conectividad.',
        tags: ['Topología distribuida', 'Sin punto central de falla', 'Auto-organizada'],
        youtube: 'https://www.youtube.com/watch?v=hr7SUSLHQkU&t=27s',
        btnLabel: 'Ver cómo funciona una red Mesh'

    },
    sdr: {
        badge: '<span class="badge badge-radio">SDR</span>',
        titulo: 'Radio Definido por Software',
        imagen: '../recursos/imagenes/galeria/sdr.png',
        texto: 'A diferencia del hardware de radio convencional, el SDR implementa los protocolos de comunicación completamente en software. Permite modificar frecuencias, modulaciones y protocolos sin cambiar el hardware físico, reduciendo costos y aumentando la flexibilidad.',
        tags: ['Procesamiento digital', 'Protocolos flexibles', 'Bajo costo'],
        youtube:'https://www.youtube.com/watch?v=PX4AwcY-Bis',
        btnLabel: 'SDR soluciones sostenibles',
    },
    mosy: {
        badge: '<span class="badge badge-sistema">SISTEMA</span>',
        titulo: 'MosyNetI',
        imagen: '../recursos/imagenes/galeria/mosyneti.png',
        texto: 'MosyNetI es el sistema de gestión desarrollado en UAM-I para administrar la intranet comunitaria. Desde una interfaz web permite monitorear el estado de los nodos, gestionar usuarios y visualizar el tráfico de la red.',
        tags: ['Software libre', 'Interfaz web', 'Monitoreo en tiempo real'],
        youtube:'https://www.youtube.com/watch?v=l0e_VLV88FM&t=63s',
        btnLabel: 'Conoce el sistema MosyNetI'
    },
    sob: {
        badge: '<span class="badge badge-politica">POLÍTICA</span>',
        titulo: 'Soberanía tecnológica',
        imagen: '../recursos/imagenes/galeria/soberania.jpg',
        texto: 'La soberanía tecnológica plantea que las comunidades deben tener control real sobre su infraestructura digital: definiendo el acceso, la administración de los datos y qué servicios se ofrecenn.',
        tags: ['Autonomía comunitaria', 'Control de datos', 'Sin dependencia externa']
    }
};

function openModal(key) {
    const d = datosModal[key];

    document.getElementById('modal-badge').innerHTML = d.badge;
    document.getElementById('modal-title').textContent = d.titulo;
    document.getElementById('modal-body').textContent = d.texto;
    document.getElementById('modal-img').src = d.imagen;
    document.getElementById('modal-img').alt = d.titulo;
    document.getElementById('modal-tags').innerHTML = d.tags
        .map(t => `<span class="modal-tag">${t}</span>`)
        .join('');

    const videoContainer = document.getElementById('modal-video');

    if (videoContainer) {
        if (d.youtube) {
            videoContainer.innerHTML = `
            <a href="${d.youtube}" target="_blank" rel="noopener noreferrer" class="youtube-btn">
                <svg width="22" height="22" viewBox="0 0 24 24">
                    <rect width="24" height="24" rx="6" fill="#FF0000"/>
                    <path d="M19.5 12c0 1.1-.1 2.2-.3 2.8-.3.8-.9 1.4-1.6 1.6-.8.2-3.6.3-5.6.3s-4.8-.1-5.6-.3c-.8-.2-1.4-.8-1.6-1.6C4.1 14.2 4 13.1 4 12s.1-2.2.3-2.8c.2-.8.8-1.4 1.6-1.6C6.7 7.4 9.5 7.3 11.5 7.3s4.8.1 5.6.3c.7.2 1.3.8 1.6 1.6.2.6.3 1.7.3 2.8z" fill="white"/>
                    <path d="M10 9.5v5l4.5-2.5L10 9.5z" fill="#FF0000"/>
                </svg>
                ${d.btnLabel} →
            </a>
            `;
        } else {
            videoContainer.innerHTML = '';
        }
    }
    document.getElementById('modal-backdrop').classList.add('open');
    document.body.style.overflow = 'hidden';
}

function closeModal() {
    document.getElementById('modal-backdrop').classList.remove('open');
    document.body.style.overflow = '';
}

function closeModalOutside(event) {
    if (event.target === document.getElementById('modal-backdrop')) {
        closeModal();
    }
}


// ==========================================
// MÓDULO DE AVISOS: LÓGICA DE LA PILA Y MODAL
// ==========================================
document.addEventListener("DOMContentLoaded", () => {

    // ==========================================
    // TRUCO: Calcular ruta base dinámica para CSS e Imágenes
    // ==========================================
    let rutaBase = "";
    const scriptActual = document.querySelector('script[src*="secciones.js"]');
    if (scriptActual) {
        rutaBase = scriptActual.getAttribute("src").replace('scripts/secciones.js', '');
    } else {
        rutaBase = "../"; // Respaldo
    }

    const estiloAvisos = document.createElement("link");
    estiloAvisos.rel = "stylesheet";
    estiloAvisos.href = rutaBase + "estilos/avisos.css"; 
    document.head.appendChild(estiloAvisos);


    // ==========================================
    // TRUCO: Inyectar Viewport para que los celulares obedezcan
    // ==========================================
    if (!document.querySelector("meta[name='viewport']")) {
        const viewportMeta = document.createElement("meta");
        viewportMeta.name = "viewport";
        viewportMeta.content = "width=device-width, initial-scale=1.0, maximum-scale=1.0";
        document.head.appendChild(viewportMeta);
    }
    
    // 1. Llamamos a Python para que nos dé los avisos reales
    // Todo inicia con el fetch
    fetch('/cgi-bin/obtener_avisos.py')
        .then(respuesta => respuesta.json())
        .then(avisosPendientes => {
            
            // 1. Si de plano no hay avisos en la BD, detenemos todo, no tiene caso mostrar la campana
            if (avisosPendientes.length === 0) {
                return; 
            }

            let indiceActual = 0;

            // 2. Creamos TODOS los contenedores HTML (Slide-in, Modal)
            const slideIn = document.createElement("div");
            slideIn.className = "aviso-slide-in";
            
            const modalOverlay = document.createElement("div");
            modalOverlay.className = "aviso-modal-overlay";
            modalOverlay.innerHTML = `
                <div class="aviso-modal-content">
                    <button class="btn-cerrar-aviso" id="btn-cerrar-modal" style="position: absolute; top: 15px; right: 20px;">✖</button>
                    <img src="" alt="Imagen del aviso" class="aviso-modal-imagen" id="modal-img">
                    <h2 id="modal-titulo" style="color: #52b788; margin-top: 0;"></h2>
                    <p id="modal-texto" style="line-height: 1.6; color: #cbd5e1;"></p>
                    <a href="#" target="_blank" id="modal-link" class="btn-aviso-accion" style="display: none; margin-top: 15px;">🔗 Ver más información</a>
                </div>
            `;

            document.body.appendChild(slideIn);
            document.body.appendChild(modalOverlay);

            // 3. Creamos la Campanita SIEMPRE (para que puedas invocar los avisos si los cerraste)
            const btnCampana = document.createElement("button");
            btnCampana.innerHTML = "🔔";
            btnCampana.title = "Ver avisos nuevamente";
            btnCampana.style.cssText = "position: fixed; bottom: 30px; left: 30px; background: #2d6a4f; color: white; border: none; border-radius: 50%; width: 50px; height: 50px; font-size: 1.5em; cursor: pointer; box-shadow: 0 5px 15px rgba(0,0,0,0.5); z-index: 9997; transition: transform 0.3s;";
            
            btnCampana.addEventListener("click", () => {
                // Borramos la cookie de silencio
                document.cookie = "avisos_silenciados=; expires=Thu, 01 Jan 1970 00:00:00 UTC; path=/;";
                indiceActual = 0;
                slideIn.classList.remove("mostrar");
                setTimeout(() => mostrarAviso(indiceActual), 500);
            });
            
            btnCampana.addEventListener("mouseenter", () => btnCampana.style.transform = "scale(1.1)");
            btnCampana.addEventListener("mouseleave", () => btnCampana.style.transform = "scale(1)");
            
            document.body.appendChild(btnCampana);

            // 4. Funciones
            function mostrarAviso(indice) {
                if (indice >= avisosPendientes.length) {
                    slideIn.classList.remove("mostrar");
                    document.cookie = "avisos_silenciados=true; max-age=86400; path=/;";
                    return;
                }

                const aviso = avisosPendientes[indice];

                slideIn.innerHTML = `
                    <div class="aviso-header">
                        <h3 class="aviso-titulo">${aviso.titulo}</h3>
                        <button class="btn-cerrar-aviso" id="btn-cerrar-slide">✖</button>
                    </div>
                    <div class="aviso-cuerpo">
                        <p>${aviso.texto_corto}</p>
                        <button class="btn-aviso-accion" id="btn-expandir">Leer más</button>
                    </div>
                `;

                setTimeout(() => slideIn.classList.add("mostrar"), 500);

                document.getElementById("btn-cerrar-slide").addEventListener("click", () => {
                    slideIn.classList.remove("mostrar");
                    indiceActual++;
                    setTimeout(() => mostrarAviso(indiceActual), 500); 
                });

                document.getElementById("btn-expandir").addEventListener("click", () => {
                    abrirModal(aviso);
                });
            }

            function abrirModal(aviso) {
                document.getElementById("modal-titulo").innerText = aviso.titulo;
                document.getElementById("modal-texto").innerText = aviso.texto_completo;
                
                const img = document.getElementById("modal-img");
                if (aviso.imagen_ruta) {
                    img.src = rutaBase + aviso.imagen_ruta;
                    img.style.display = "block";
                } else {
                    img.style.display = "none";
                }

                const link = document.getElementById("modal-link");
                if (aviso.enlace_url) {
                    link.href = aviso.enlace_url;
                    link.style.display = "inline-block";
                } else {
                    link.style.display = "none";
                }

                modalOverlay.classList.add("activo");
            }

            document.getElementById("btn-cerrar-modal").addEventListener("click", () => {
                modalOverlay.classList.remove("activo");
            });

            // 5. EL ARRANQUE INTELIGENTE
            // Si NO existe la galleta del silencio, lanzamos la ventana automáticamente
            if (!document.cookie.includes("avisos_silenciados=true")) {
                mostrarAviso(indiceActual);
            }
            
        })
        .catch(error => console.error("Error al conectar con la base de datos de avisos:", error));
});
