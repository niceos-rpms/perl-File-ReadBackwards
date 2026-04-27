Name:           perl-File-ReadBackwards
Version:        1.06
Release:        1%{?dist}
Summary:        Read a file backwards by lines
Summary(ru):    Чтение файла построчно в обратном порядке

License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/File-ReadBackwards
Source0:        https://cpan.metacpan.org/authors/id/P/PL/PLICEASE/File-ReadBackwards-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(Test::More)

%description
This module reads a file backwards line by line. It is simple to use, memory
efficient and fast. It supports both an object and a tied handle interface.

%description -l ru
Модуль читает файл построчно в обратном порядке. Он прост в использовании,
экономно расходует память и работает быстро. Поддерживает объектный интерфейс и
интерфейс через привязанный файловый дескриптор (tied handle).

%package        tests
Summary:        Tests for %{name}
Summary(ru):    Тесты для %{name}
Requires:       %{name} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       perl(Test::Harness)

%description -n %{name}-tests
Installed tests from %{name}. Execute them with "%{_libexecdir}/%{name}/test".

%description -l ru -n %{name}-tests
Установленные тесты %{name}. Запускайте через "%{_libexecdir}/%{name}/test".

%prep
%autosetup -n File-ReadBackwards-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

# RU: Помогаем генераторам распознать Perl-скрипты.
# EN: Help generators recognize Perl scripts.
for f in t/*.t; do
    %{__perl} -i -MConfig -ple 'print $Config{startperl} if $. == 1 && !s{\A#!.*perl\b}{$Config{startperl}}' "$f"
    chmod +x "$f"
done

%install
%make_install

# RU: Устанавливаем тесты и раннер.
# EN: Install tests and a test runner.
install -d %{buildroot}%{_libexecdir}/%{name}
cp -a t %{buildroot}%{_libexecdir}/%{name}/
cat > %{buildroot}%{_libexecdir}/%{name}/test <<'EOF'
#!/bin/sh
set -e
cd %{_libexecdir}/%{name}
exec prove -I . -j "$(getconf _NPROCESSORS_ONLN)"
EOF
chmod +x %{buildroot}%{_libexecdir}/%{name}/test

find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
make %{?_smp_mflags} test

%files -f %{name}.files
%doc Changes README

%files tests
%{_libexecdir}/%{name}

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 1.06-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
