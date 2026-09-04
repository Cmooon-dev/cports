pkgname = "umbriel"
pkgver = "1.1.0"
pkgrel = 0
build_style = "meson"
configure_args = ["-Dinit=dinit"]
hostmakedepends = [
    "cmake",
    "git",
    "meson",
    "pkgconf",
]
makedepends = [
    "cairo-devel",
    "dinit-chimera",
    "dinit-dbus",
    "lcms2-devel",
    "libdisplay-info-devel",
    "libdrm-devel",
    "libei-devel",
    "libinput-devel",
    "libxkbcommon-devel",
    "mesa-devel",
    "nlohmann-json",
    "pango-devel",
    "pixman-devel",
    "tomlplusplus-devel",
    "wayland-protocols",
    "wlroots0.20-devel",
]
depends = ["xwayland-satellite"]
pkgdesc = "Wayland compositor with scrolling, dwindle and master layouts"
license = "MIT"
url = "https://github.com/noctalia-dev/umbriel"
source = f"https://github.com/noctalia-dev/umbriel/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "b1032404060f4c0d5e783ac0bf3acde70e0f49a2f67c85c3b998cdbad230d13c"


def post_install(self):
    self.install_license("LICENSE")
