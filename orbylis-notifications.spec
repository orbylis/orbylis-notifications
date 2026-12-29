
Name:           orbylis-notifications
Version:        27.0
Release:        %autorelease -b 15
Summary:        Notification server of Orbylis Desktop
License:        GPL-3.0-or-later AND LGPL-2.1-or-later
URL:            https://github.com/orbylis/orbylis-notifications
# This spec lives in the source repository; the archive is "git archive" of the released commit
Source0:        %{name}-%{version}.tar.gz

BuildRequires:  meson
BuildRequires:  xorg-x11-server-Xvfb
BuildRequires:  dbus-daemon
BuildRequires:  gcc
BuildRequires:  vala
BuildRequires:  gettext
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib
BuildRequires:  sassc
BuildRequires:  git
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(granite-9)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(gtk4-wayland)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(libcanberra)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  libcanberra-devel
BuildRequires:  pkgconfig(libadwaita-1)
Requires:       orbylis-gala >= 27.0-21

%description
Shows the notifications apps send, as bubbles on the screen.

It originated at elementary OS (https://github.com/elementary/notifications)
and is now maintained by Orbylis Desktop.

%prep
%autosetup

%build
%meson 
%meson_build

%install
%meson_install

%check
# as the repositories' CI runs them: a virtual X display, no accessibility bus, software rendering
export LANG=C.UTF-8 NO_AT_BRIDGE=1 GTK_A11Y=none GSK_RENDERER=cairo GSETTINGS_BACKEND=memory GDK_BACKEND=x11
export XDG_RUNTIME_DIR="$(mktemp -d)"
# the server test decodes pictures, and glycin's sandbox cannot start in a build root; CI runs it
xvfb-run -a -s '-screen 0 1280x800x24' dbus-run-session -- meson test -C %{_vpath_builddir} --print-errorlogs --timeout-multiplier 3 \
    $(meson test -C %{_vpath_builddir} --list | grep -v ':server$')

%files
%license LICENSE
%{_bindir}/org.orbylis.notifications
%{_bindir}/org.orbylis.notifications.demo
%{_datadir}/applications/org.orbylis.notifications.demo.desktop
%{_datadir}/glib-2.0/schemas/org.orbylis.notifications.gschema.xml
%{_datadir}/icons/hicolor/32x32/apps/org.orbylis.notifications.svg
%{_datadir}/icons/hicolor/32x32@2/apps/org.orbylis.notifications.svg
%{_datadir}/icons/hicolor/48x48/apps/org.orbylis.notifications.svg
%{_datadir}/icons/hicolor/48x48@2/apps/org.orbylis.notifications.svg
%{_metainfodir}/org.orbylis.notifications.metainfo.xml

%changelog
%autochangelog
