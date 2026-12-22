# Maintainer: n4n15
pkgname=ladybird-appimage
pkgver=2026.52.0
pkgrel=1
pkgdesc="Ladybird web browser (official upstream AppImage)"
arch=('x86_64')
url="https://ladybird.org/"
license=('BSD-2-Clause')
depends=('fuse2')
options=('!strip')
_filename="ladybird-${pkgver}-Linux-x86_64.AppImage"
source=("${_filename}::https://github.com/n4n15/ladybird-appimage/releases/download/v${pkgver}/${_filename}")
sha256sums=('c0ed8535a8fac64326ac41741c7bc0f848fcc9c21369a5936ffe643452912ce8')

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
