#!/bin/bash
#
# Script for building a universal binary package from the source package (tarball).
# Typical use:
#
#   ./build-universal.sh affyio_1.5.8.tar.gz
#
# Note that this scripts does NOT check the source package!
#
# Author: Hervé Pagès <hpages.on.github@gmail.com>
# Last modified: 2007-08-11

INST_SCRIPT=`dirname "$0"`/macosx-inst-pkg.sh
MKTGZ_SCRIPT=`dirname "$0"`/macos-make-tarball.sh

. $INST_SCRIPT

PKG_TYPE=`echo 'cat(.Platform$pkgType)' | $R_CMD --no-echo`

$MKTGZ_SCRIPT "$R_LIBS/$pkgname" "$PKG_TYPE"
