# The build doesn't produce symbols and build fails without them
# No idea how I could force any
%global debug_package %{nil}

%global srcname specter-fansub-tools

%global date   20221113
%global commit 20d6fea7c8d7ba7c56f651f2c90c56de60d46c2c

Name:           assytics
Version:        0^%{date}.%(c=%{commit}; echo ${c:0:7})
Release:        2%{?dist}
Summary:        Performance profiler for ASS subtitles using libass
# no explicit license in upstream, but compiles against ISC lib
License:        ISC
URL:            https://github.com/N0r01/specter-fansub-tools
Source0:        %{url}/archive/%{commit}.tar.gz
Source1:        assytics
Patch1:         0001-assytics-Add-full-and-half-frame-time-to-graphs-chan.patch
Patch2:         0002-assytics-Fix-outputfilename-never-being-set.patch
Patch3:         0003-assytics-Fix-integer-truncation-drift.patch
Patch4:         0004-assytics-Remove-stride-from-image_size-calculation.patch
Patch5:         0005-assytics-Implement-getopt_long-for-handling-more-com.patch
Patch6:         0006-assytics-Add-resolution-option.patch
Patch7:         0007-assytics-Add-font-dir-option-and-ass_add_font-usage.patch
Patch8:         0008-assytics-Add-fps-option.patch

BuildRequires:  gcc
BuildRequires:  libass-devel

Requires:       python3-matplotlib
Enhances:       aegisub%{?_isa}


%description
This project seeks to profile the performance of your .ass subtitle file. This
is intended for fansub groups that make heavy use of masking and typesetting
(or other visual tricks) in order to provide a much more immersive viewing
experience.


%prep
%autosetup -n %{srcname}-%{commit} -p1


%build
cd assytics
%build_cc -o assytics-profiler libass_profiler.c -fPIE -lass -pie

sed -i '1 i #!/bin/python3' graph_statistics_csv.py


%install
cd assytics
install -m755 -D assytics-profiler %{buildroot}%{_bindir}/assytics-profiler
install -m755 -D graph_statistics_csv.py %{buildroot}%{_bindir}/assytics-graph
install -m755 -D %{SOURCE1} %{buildroot}%{_bindir}/assytics


%files
%doc assytics/README.md
%{_bindir}/assytics*


%changelog
* Tue Dec 29 2026 Tarulia <mihawk.90+git@googlemail.com> - 0^20221113.20d6fea-2
- rebased patches again to fix incorrect merge conflict resolution

* Mon Dec 28 2026 Tarulia <mihawk.90+git@googlemail.com> - 0^20221113.20d6fea-1
- initial packaging
- custom wrapper script
- PR#1 patch
