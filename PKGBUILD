# Maintainer: n4n15
pkgname=ladybird-appimage
pkgver=2026.51.0
pkgrel=1
pkgdesc="Ladybird web browser (official upstream AppImage)"
arch=('x86_64')
url="https://ladybird.org/"
license=('BSD-2-Clause')
depends=('fuse2')
options=('!strip')
_filename="ladybird-${pkgver}-Linux-x86_64.AppImage"
source=("${_filename}::https://github.com/n4n15/ladybird-appimage/releases/download/v${pkgver}/${_filename}")
sha256sums=('553cf614e2f60fc8dc5a0c953b8c47c1b2c9c732cf721f185aa981c1e26a5190')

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
