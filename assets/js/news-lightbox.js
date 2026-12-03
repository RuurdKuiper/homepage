// GLightbox 3.3.1 handles the image viewer; thumbnail styling stays in the theme.
if (document.querySelector('.news-card__media') && typeof GLightbox === 'function') {
  GLightbox({
    selector: '.news-card__media',
    openEffect: 'fade',
    closeEffect: 'fade',
    slideEffect: 'fade',
    closeOnOutsideClick: true,
    touchNavigation: true,
    keyboardNavigation: true,
    zoomable: true
  });
}
