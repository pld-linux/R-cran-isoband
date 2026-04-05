%define		fversion	%(echo %{version} |tr r -)
%define		modulename	isoband
Summary:	Generate isolines and isobands from regularly spaced elevation grids
Name:		R-cran-%{modulename}
Version:	0.3.0
Release:	1
License:	MIT
Group:		Applications/Math
Source0:	https://cran.r-project.org/src/contrib/%{modulename}_%{fversion}.tar.gz
# Source0-md5:	0b811a225740b6e4ae0afcdd64f11407
URL:		https://cran.r-project.org/package=%{modulename}
BuildRequires:	R
BuildRequires:	R-cran-cli
BuildRequires:	R-cran-cpp11
BuildRequires:	R-cran-rlang
Requires:	R
Requires:	R-cran-cli
Requires:	R-cran-rlang
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
A fast C++ implementation to generate contour lines (isolines) and
contour polygons (isobands) from regularly spaced grids containing
elevation data.

%prep
%setup -q -c

%build
R CMD build --no-build-vignettes %{modulename}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/R/library
R CMD INSTALL %{modulename} --library=$RPM_BUILD_ROOT%{_libdir}/R/library

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc %{modulename}/DESCRIPTION
%{_libdir}/R/library/%{modulename}
