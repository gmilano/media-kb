"""154-D1: armc.CONTAINER_BOXES omits mfra/moof/traf, so pass 153's walker cannot
SEE the fragmented layout at all.  This module widens it without editing p153's file."""
import armc
EXTRA={b"mfra",b"moof",b"traf",b"mvex",b"edts",b"dinf",b"mfra"}
armc.CONTAINER_BOXES = set(armc.CONTAINER_BOXES) | EXTRA
