
document.querySelectorAll('.topic-author').forEach(link => {
    link.addEventListener('click', (e) => {
        e.stopPropagation();
    });
});
