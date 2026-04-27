Name:           sassc
Version:        3.6.2
Release:        1%{?dist}

Summary:        Wrapper around libsass to compile CSS stylesheets
Summary(ru):    Обёртка над libsass для компиляции CSS

License:        MIT
URL:            http://github.com/sass/sassc
Source0:        https://github.com/sass/sassc/archive/%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  automake
BuildRequires:  gcc-c++
BuildRequires:  libsass-devel >= %{version}
BuildRequires:  libtool
BuildRequires:  make

%description
SassC is a wrapper around libsass used to generate a useful command-line
application that can be installed and packaged for several operating systems.

%description -l ru
SassC — обёртка над libsass, предоставляющая удобную утилиту командной строки
для компиляции Sass/SCSS в CSS и упаковки под разные операционные системы.

%prep
%autosetup
autoreconf -fiv

%build
%configure
%make_build

%install
%make_install

%files
%license LICENSE
%doc Readme.md
%{_bindir}/%{name}

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 3.6.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
