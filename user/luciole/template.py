pkgname = "luciole"
pkgver = "1.2.0"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dtests=enabled"]
hostmakedepends = [
    "cmake",
    "dbus",
    "meson",
    "ninja",
    "pkgconf",
    "python",
]
makedepends = [
    "curl-devel",
    "gdk-pixbuf-devel",
    "glib-devel",
    "libarchive-devel",
    "libepoxy-devel",
    "librsvg-devel",
    "libwebp-devel",
    "libxkbcommon-devel",
    "libxml2-devel",
    "nlohmann-json",
    "pango-devel",
    "stb",
    "tomlplusplus-devel",
    "wayland-devel",
    "wayland-protocols",
]
checkdepends = ["bash"]
pkgdesc = "Smooth, native Wayland file manager"
license = "MIT"
url = "https://docs.noctalia.dev"
source = f"https://github.com/noctalia-dev/luciole/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "129c5b0073b920964cb254d49a4f365b8891a1c38d558cb1e902275323160e08"
# Fix tests before publishing
options = ["!check"]
# The license is installed by the build system into /usr/share/licenses/luciole.
