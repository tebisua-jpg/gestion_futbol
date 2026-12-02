const form=document.querySelector('#record-form');
if(form){let id=null;const mod=form.dataset.module,feedback=document.querySelector('#feedback');
const error=async r=>{let x=await r.json();return JSON.stringify(x.detail||x.mensaje||x)};
for(const b of document.querySelectorAll('[data-edit]'))b.onclick=()=>{const r=JSON.parse(b.dataset.edit);id=r.id;for(const el of form.querySelectorAll('[name]'))el.value=r[el.name]??'';document.querySelector('#form-title').textContent='Editar registro '+id;form.scrollIntoView({behavior:'smooth'})};
form.onreset=()=>{id=null;feedback.textContent='';document.querySelector('#form-title').textContent=form.dataset.newTitle||'Nuevo registro'};
form.onsubmit=async e=>{e.preventDefault();feedback.textContent='';try{const data={};for(const el of form.querySelectorAll('[name]')){let v=el.value;if(v===''&&!el.required&&el.name!=='foto')continue;data[el.name]=v===''?null:el.dataset.type==='boolean'?v==='true':['integer','number'].includes(el.dataset.type)?Number(v):v}const file=document.querySelector('#photo-file')?.files[0];if(file){const fd=new FormData();fd.append('file',file);const upload=await fetch('/multimedia/jugadores',{method:'POST',body:fd});if(!upload.ok)throw Error(await error(upload));data.foto=(await upload.json()).url}const r=await fetch('/'+mod+(id?'/'+id:''),{method:id?'PUT':'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});if(!r.ok)throw Error(await error(r));location.reload()}catch(e){feedback.textContent=e.message;feedback.scrollIntoView({behavior:'smooth',block:'center'})}};
for(const b of document.querySelectorAll('[data-delete]'))b.onclick=async()=>{if(!confirm('¿Confirmar operación?'))return;try{const r=await fetch('/'+mod+'/'+b.dataset.delete,{method:'DELETE'});if(!r.ok)throw Error(await error(r));location.reload()}catch(e){feedback.textContent=e.message;feedback.scrollIntoView({behavior:'smooth',block:'center'})}};
}

// ========================================
// VISTA PREVIA DE FOTOGRAFIAS DE JUGADORES
// ========================================

(() => {
    const photoInput = document.querySelector('#photo-file');
    const photoPreview = document.querySelector('#photo-preview');
    const photoUrl = document.querySelector('#foto');
    const playerForm = document.querySelector('#record-form');
    const feedback = document.querySelector('#feedback');

    if (!photoInput || !photoPreview || !playerForm) return;

    let objectUrl = null;

    function clearPreview() {
        if (objectUrl) {
            URL.revokeObjectURL(objectUrl);
            objectUrl = null;
        }

        photoPreview.removeAttribute('src');
        photoPreview.hidden = true;
    }

    function showPreview(url) {
        clearPreview();

        if (!url) return;

        photoPreview.src = url;
        photoPreview.hidden = false;
    }

    photoPreview.addEventListener('error', () => {
        photoPreview.hidden = true;
    });

    photoInput.addEventListener('change', () => {
        clearPreview();

        const file = photoInput.files[0];

        if (feedback) feedback.textContent = '';

        if (!file) {
            showPreview(photoUrl?.value);
            return;
        }

        const allowedTypes = [
            'image/jpeg',
            'image/png',
            'image/webp'
        ];

        if (!allowedTypes.includes(file.type)) {
            feedback.textContent =
                'Selecciona una imagen JPG, PNG o WEBP.';

            photoInput.value = '';
            return;
        }

        if (file.size > 5 * 1024 * 1024) {
            feedback.textContent =
                'La imagen no puede superar los 5 MB.';

            photoInput.value = '';
            return;
        }

        objectUrl = URL.createObjectURL(file);

        photoPreview.src = objectUrl;
        photoPreview.hidden = false;
    });

    photoUrl?.addEventListener('change', () => {
        if (!photoInput.files.length) {
            showPreview(photoUrl.value.trim());
        }
    });

    document.querySelectorAll('[data-edit]').forEach(button => {
        button.addEventListener('click', () => {
            const player = JSON.parse(button.dataset.edit);

            photoInput.value = '';

            showPreview(player.foto);
        });
    });

    playerForm.addEventListener('reset', () => {
        clearPreview();
    });

})();

// ========================================
// VISUALIZACION AMPLIADA DE FOTOGRAFIAS
// ========================================

(() => {
    const photos = document.querySelectorAll('.player-photo img');

    if (!photos.length) return;

    const modal = document.createElement('div');

    modal.className = 'player-photo-modal';

    modal.innerHTML = `
        <div class="player-photo-modal-content">

            <button type="button"
                    class="player-photo-close"
                    aria-label="Cerrar fotografía">
                &times;
            </button>

            <img id="expanded-player-photo"
                 alt="Fotografía del jugador">

            <h2 id="expanded-player-name"></h2>

            <p id="expanded-player-shirt"></p>

        </div>
    `;

    document.body.appendChild(modal);

    const expandedPhoto = modal.querySelector(
        '#expanded-player-photo'
    );

    const expandedName = modal.querySelector(
        '#expanded-player-name'
    );

    const expandedShirt = modal.querySelector(
        '#expanded-player-shirt'
    );

    function closeModal() {
        modal.classList.remove('is-visible');
    }

    photos.forEach(photo => {

        photo.style.cursor = 'zoom-in';
        photo.title = 'Clic para ampliar fotografía';

        photo.addEventListener('click', () => {

            const row = photo.closest('tr');
            const editButton = row?.querySelector('[data-edit]');

            if (!editButton) return;

            const player = JSON.parse(editButton.dataset.edit);

            expandedPhoto.src = photo.src;

            expandedName.textContent =
                player.nombre_completo;

            expandedShirt.textContent =
                'Camiseta N.° ' + player.numero_camiseta;

            modal.classList.add('is-visible');

        });

    });

    modal.querySelector('.player-photo-close')
        .addEventListener('click', closeModal);

    modal.addEventListener('click', event => {
        if (event.target === modal) {
            closeModal();
        }
    });

    document.addEventListener('keydown', event => {
        if (event.key === 'Escape') {
            closeModal();
        }
    });

})();

