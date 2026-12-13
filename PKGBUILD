# Maintainer: n4n15
pkgname=ladybird-appimage
pkgver=2026.50.2
pkgrel=1
pkgdesc="Ladybird web browser (official upstream AppImage)"
arch=('x86_64')
url="https://ladybird.org/"
license=('BSD-2-Clause')
depends=('fuse2')
options=('!strip')
_filename="ladybird-${pkgver}-Linux-x86_64.AppImage"
source=("${_filename}::https://github.com/n4n15/ladybird-appimage/releases/download/v${pkgver}/${_filename}")
sha256sums=('beaef05c8bfb3317b489185598f3c584f5d04f4176f06e341ef5fcd2af71348b')

package() {
  install -Dm755 "${srcdir}/${_filename}" "${pkgdir}/opt/ladybird/ladybird.AppImage"
  install -d "${pkgdir}/usr/bin"
  ln -s /opt/ladybird/ladybird.AppImage "${pkgdir}/usr/bin/ladybird"

  install -Dm644 "${startdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/ladybird.desktop" <<'EOF'
[Desktop Entry]
Name=Ladybird
Comment=Independent web browser
Exec=ladybird %U
Terminal=false
Type=Application
Categories=Network;WebBrowser;
MimeType=text/html;text/xml;application/xhtml+xml;x-scheme-handler/http;x-scheme-handler/https;
EOF
}
