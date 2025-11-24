Summary:	A clean and modern Sphinx theme
Summary(pl.UTF-8):	Czysty i nowoczesny motyw Sphinksa
Name:		python3-piccolo_theme
Version:	0.24.0
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/piccolo_theme/
Source0:	https://files.pythonhosted.org/packages/source/p/piccolo_theme/piccolo_theme-%{version}.tar.gz
# Source0-md5:	41613d3ca10a044935f67e7fa12a7485
URL:		https://pypi.org/project/piccolo_theme/
BuildRequires:	python3-modules >= 1:3.6.0
BuildRequires:	python3-setuptools >= 1:42
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
Requires:	python3-modules >= 1:3.6.0
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A clean and modern Sphinx theme.

%description -l pl.UTF-8
Czysty i nowoczesny motyw Sphinksa.

%prep
%setup -q -n piccolo_theme-%{version}

%build
%py3_build

%install
rm -rf $RPM_BUILD_ROOT

%py3_install

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{py3_sitescriptdir}/piccolo_theme
%{py3_sitescriptdir}/piccolo_theme-%{version}-py*.egg-info
