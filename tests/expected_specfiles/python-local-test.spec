Name:           python-local-test
Version:        0.12.2
Release:        %autorelease
# Fill in the actual package summary to submit package to Fedora
Summary:        Test package

# Check if the automatically generated License and its spelling is correct for Fedora
# https://docs.fedoraproject.org/en-US/packaging-guidelines/LicensingGuidelines/
License:        MIT AND MIT-0
URL:            ...
# Replace ... with the actual URL/path to the source archive
Source:         ...

BuildArch:      noarch


# Fill in the actual package description to submit package to Fedora
%global _description %{expand:
This is package 'local-test' generated automatically by pyp2spec.}

%description %_description

%package -n     python3-local-test
Summary:        %{summary}

%description -n python3-local-test %_description

# For official Fedora packages, review which extras should be actually packaged
# See: https://docs.fedoraproject.org/en-US/packaging-guidelines/Python/#Extras
%pyproject_extras_subpkg -n python3-local-test test


%prep
# Replace ... with the actual archive name
%autosetup -p1 -n ...-%{version}


%generate_buildrequires
# Keep only those extras which you actually want to package or use during tests
%pyproject_buildrequires --extras test


%build
%pyproject_wheel


%install
%pyproject_install
# Automatically extracted from wheel
%pyproject_save_files --assert-license local_test


%check
%pyproject_check_import
# Keep it here if project defines the license as SPDX expression in project.license key of pyproject.toml
%pyproject_verify_license


%files -n python3-local-test -f %{pyproject_files}
%{_bindir}/conf2spec
%{_bindir}/pyp2conf
%{_bindir}/pyp2spec


%changelog
%autochangelog