(function($) {
  "use strict";

  // Hauteur de la barre fixe en haut (mobile/tablette) ; 0 quand la barre est latérale
  function navOffset() {
    var nav = $("#sideNav");
    return window.innerWidth < 992 ? nav.outerHeight() : 0;
  }

  $('a.js-scroll-trigger[href*="#"]:not([href="#"])').click(function() {
    if (location.pathname.replace(/^\//, '') == this.pathname.replace(/^\//, '') && location.hostname == this.hostname) {
      var target = $(this.hash);
      target = target.length ? target : $('[name=' + this.hash.slice(1) + ']');
      if (target.length) {
        $('html, body').animate({
          scrollTop: (target.offset().top - navOffset())
        }, 1000, "easeInOutExpo");
        return false;
      }
    }
  });

  $('.js-scroll-trigger').click(function() {
    $('.navbar-collapse').collapse('hide');
  });

  $('body').scrollspy({
    target: '#sideNav',
    offset: 80
  });

})(jQuery);
