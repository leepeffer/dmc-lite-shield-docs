// Old shared links pointed to a section of the firmware page. That section is now the Rev 2 page.
if (location.hash === '#first-five-v2-boards-swapped-pinouts') {
  location.replace(new URL('../../rev-2/', location.href.split('#')[0]));
}
