Name:           isa-l
Version:        2.31.1
Release:        1%{?dist}
Summary:        Intel(R) Intelligent Storage Acceleration Library
Summary(ru):    Библиотека Intel(R) Intelligent Storage Acceleration

License:        BSD-3-Clause
URL:            https://github.com/intel/isa-l
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz

# RU: Патчи из Fedora/upstream: исправления предупреждений компилятора и корректность на разных архитектурах.
# EN: Fedora/upstream patches: fix compiler warnings and correctness on various architectures.
Patch1:         https://src.fedoraproject.org/rpms/isa-l/raw/rawhide/f/0001-Address-compiler-warnings-on-ppc64le-and-s390x.patch
Patch2:         https://src.fedoraproject.org/rpms/isa-l/raw/rawhide/f/0001-igzip-fix-header-construction-in-Big-Endian-systems.patch
Patch3:         https://src.fedoraproject.org/rpms/isa-l/raw/rawhide/f/0001-Address-type-mismatch-warnings-on-aarch64.patch
Patch4:         https://src.fedoraproject.org/rpms/isa-l/raw/rawhide/f/0001-igzip-Fix-aarch64-registry-width-for-bfinal.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

ExcludeArch:    %{ix86}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  nasm

%description
Collection of low-level functions used in storage applications. Includes fast
erasure codes implementing a general Reed-Solomon type encoding for blocks of
data, plus additional functions used for data protection, hashing, encryption,
etc. This package contains the shared library.

%description -l ru
Набор низкоуровневых функций для приложений хранения данных. Включает быстрые
коды стираний (обобщённый вариант Рида—Соломона) для блоков данных, а также
дополнительные функции для защиты данных, хэширования, шифрования и т.п.
Этот пакет содержит разделяемую библиотеку.

%package        devel
Summary:        Intel(R) Intelligent Storage Acceleration Library - devel files
Summary(ru):    Файлы для разработки ISA-L
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Development files needed to build against the ISA-L shared library.

%description -l ru -n %{name}-devel
Файлы, необходимые для разработки и сборки приложений с использованием
разделяемой библиотеки ISA-L.

%package        tools
Summary:        Intel(R) Intelligent Storage Acceleration Library - tool
Summary(ru):    Утилиты ISA-L
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-tools
CLI tools shipped with ISA-L (for example, igzip).

%description -l ru -n %{name}-tools
Утилиты командной строки, поставляемые вместе с ISA-L (например, igzip).

%prep
%autosetup -n %{name}-%{version} -p1

%build
autoreconf -v -f -i

%configure \
    --disable-static

%make_build

%check
%make_build check
%make_build test
%make_build perf

%install
%make_install

find %{buildroot} -type f -name '*.la' -delete

%ldconfig_scriptlets

%files
%license LICENSE
%{_libdir}/libisal.so.2*

%files -n %{name}-devel
%doc examples
%{_includedir}/isa-l
%{_includedir}/isa-l.h
%{_libdir}/libisal.so
%{_libdir}/pkgconfig/libisal.pc

%files -n %{name}-tools
%{_bindir}/igzip
%{_mandir}/man1/igzip.1*

%changelog
* Tue Jan 13 2026 NiceOS Team <niceos@ncsgp.ru> - 2.31.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
