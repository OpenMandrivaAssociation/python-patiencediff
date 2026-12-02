# The Rust extension is built without DWARF, so the debugsource file list is empty.
%undefine _debugsource_packages

Name:		python-patiencediff
Version:	1.0.2
Release:	1
Summary:	Patience diff algorithm
License:	GPL-2.0-or-later
Group:		Development/Python
URL:		https://github.com/breezy-team/patiencediff
Source0:	https://files.pythonhosted.org/packages/source/p/patiencediff/patiencediff-%{version}.tar.gz
Source1:	patiencediff-%{version}-vendor.tar.xz
BuildSystem:	python
BuildRequires:	pkgconfig(python3)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(setuptools-rust)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	cargo
BuildRequires:	rust

%description
Python implementation of the patience diff algorithm, with a Rust
extension. Breezy uses it for merges.

%prep
%autosetup -p1 -a1 -n patiencediff-%{version}
mkdir -p .cargo
cat > .cargo/config.toml << 'EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
export CARGO_NET_OFFLINE=true
# Wheel builds require the Rust extension. The default leaves it optional.
export CIBUILDWHEEL=1
%py_build

%files
%{_bindir}/patiencediff
%{py_platsitedir}/patiencediff
%{py_platsitedir}/patiencediff-*.*-info
