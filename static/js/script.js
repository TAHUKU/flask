document.addEventListener('DOMContentLoaded', () => {
    console.log("Halaman berhasil dimuat!");
    
    // Contoh: Animasi sederhana saat tombol diklik
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(btn => {
        btn.addEventListener('click', () => {
            btn.style.opacity = '0.7';
        });
    });
});

// register
document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form');
    const btn = document.querySelector('button');

    if (form) {
        form.addEventListener('submit', () => {
            // Mengubah teks tombol saat loading
            btn.innerHTML = 'Memproses...';
            btn.style.opacity = '0.7';
            btn.style.cursor = 'not-allowed';
        });
    }
});