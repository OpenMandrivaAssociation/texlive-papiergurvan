%global tl_name papiergurvan
%global tl_revision 73069

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1.0
Release:	%{tl_revision}.1
Summary:	Commands to work with Gurvan Paper
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/pgf/contrib/papiergurvan
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/papiergurvan.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/papiergurvan.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides commands to display Gurvan grids or Gurvan full
pages, and also the possibility to write on lines. The source for the
design of the paper can be found at http://www.sos-
ecriture.fr/2014/10/papier-gurvan.html.

