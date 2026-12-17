{% if python_alt_version -%}
%global python3_pkgversion {{ python_alt_version }}

{% endif -%}
Name:           {{python_compat_name}}
Version:        {{version}}
Release:        %autorelease
# Fill in the actual package summary to submit package to Fedora
Summary:        {{summary}}

{{ license_notice }}
License:        {{license}}
URL:            {{url}}
{% if source == "..." -%}
# Replace ... with the actual URL/path to the source archive
{% endif -%}
Source:         {{source}}
{% if declarative_buildsystem %}
BuildSystem:    pyproject
{% if top_level_modules -%}
# Automatically extracted from wheel
BuildOption(install):{% if mandate_license %} --assert-license{% endif %} {{ top_level_modules }}
{%- else -%}
# Replace ... with top-level Python module names as arguments, you can use globs
BuildOption(install):{% if mandate_license %} --assert-license{% endif %} ...
{%- endif %}
{% if extras -%}
# Keep only those extras which you actually want to package or use during tests
# If you don't want to package any of them, erase the whole line
BuildOption(generate_buildrequires): --extras {{extras}}
{% endif -%}
{% endif -%}

{% if not archful %}
BuildArch:      noarch
{%- endif %}
{% for br in additional_build_requires -%}
BuildRequires:  {{br}}
{% endfor %}

# Fill in the actual package description to submit package to Fedora
%global _description %{expand:
This is package '{{name}}' generated automatically by pyp2spec.}

%description %_description

{% if not python_alt_version -%}
%package -n     python{{python3_pkgversion}}-{{compat_name}}
Summary:        %{summary}
{% if compat %}
Conflicts:      python{{python3_pkgversion}}-{{name}}
Provides:       deprecated()
{% endif %}
%description -n python{{python3_pkgversion}}-{{name}} %_description
{% endif -%}

{% if extras %}
# For official Fedora packages, review which extras should be actually packaged
# See: https://docs.fedoraproject.org/en-US/packaging-guidelines/Python/#Extras
%pyproject_extras_subpkg -n python{{python3_pkgversion}}-{{name}} {{extras}}
{% endif %}

{% if not declarative_buildsystem -%}
%prep
{% if source == "..." -%}
# Replace ... with the actual archive name
{% endif -%}
%autosetup -p1 -n {{archive_name}}-{{pypi_version}}


%generate_buildrequires
{% if extras -%}
# Keep only those extras which you actually want to package or use during tests
{% endif -%}
%pyproject_buildrequires{% if extras %} --extras {{extras}}{% endif %}


%build
%pyproject_wheel


%install
%pyproject_install
{% if automode -%}
# For official Fedora packages, including files with '*' --auto is not allowed
# Replace it with a list of relevant Python modules/globs and list extra files in %%files
%pyproject_save_files '*' --auto
{%- elif top_level_modules -%}
# Automatically extracted from wheel
%pyproject_save_files{% if mandate_license %} --assert-license{% endif %} {{ top_level_modules }}
{%- else -%}
# Add top-level Python module names here as arguments, you can use globs
%pyproject_save_files{% if mandate_license %} --assert-license{% endif %} ...
{%- endif %}


%check
{% if automode -%}
%_pyproject_check_import_allow_no_modules --top-level-only
{%- else -%}
%pyproject_check_import
# Keep it here if project defines the license as SPDX expression in project.license key of pyproject.toml
%pyproject_verify_license
{%- endif %}


{% else -%}
%check -a
# Keep it here if project defines the license as SPDX expression in project.license key of pyproject.toml
%pyproject_verify_license


{% endif -%}
%files -n python{{python3_pkgversion}}-{{compat_name}} -f %{pyproject_files}
{%- if scripts -%}
{% for script in scripts %}
%{_bindir}/{{ script }}
{%- endfor %}
{%- endif %}


%changelog
%autochangelog

