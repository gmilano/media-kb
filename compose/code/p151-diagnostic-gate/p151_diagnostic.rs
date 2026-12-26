// p151 instrument — media KB pass 151, nomination 1.
//
// Question: when c2pa-rs rejects an asset because of its extension, does the error a caller
// actually sees name (a) the offending extension, or (b) the accepted set?
//
// Run from its published location:
//   cargo run -p c2pa --features file_io --example p151_diagnostic
//
// Arm A (stock c2pa 0.93.0-dev): read path SNIFFS and succeeds; write path matches on the
//   format string and returns a bare "type is unsupported".
// Arm B (patched): the same write-path rejection names the format and the accepted set.
//
// DEFECT LOG (151-P6):
//  1. v1 called `Reader::from_file`, which does not exist here; it is
//     `Reader::default().with_file(path)`. Caught by the compiler.
//  2. The nomination asserted the site is "already located (asset_io.rs:932)". At this HEAD
//     line 932 is `supported_extension`, not an error site. A line number is not a site.
//  3. v2 tested only the READ path and would have reported "no rejection at all", inverting
//     the finding. The extension gate is on the WRITE path; reading sniffs the bytes.

use std::{fs, io::Cursor, path::Path};

fn probe_read(path: &Path) {
    println!("-- read path  : {}", path.display());
    println!(
        "   bytes      : {}",
        fs::metadata(path).map(|m| m.len()).unwrap_or(0)
    );
    match c2pa::Reader::default().with_file(path) {
        Ok(_) => println!("   result     : Ok (manifest read)"),
        Err(e) => println!("   result     : Err({e:?}) => \"{e}\""),
    }
}

fn probe_write(format: &str, bytes: &[u8]) {
    // The exact gate `Builder::sign` reaches: handler lookup by format string, bytes never read.
    let mut input = Cursor::new(bytes.to_vec());
    let mut output = Cursor::new(Vec::new());
    let store = b"dummy-manifest-store";
    match c2pa::jumbf_io::save_jumbf_to_stream(format, &mut input, &mut output, store) {
        Ok(_) => println!("-- write {format:<5}: Ok"),
        Err(e) => println!("-- write {format:<5}: Err({e:?}) => \"{e}\""),
    }
}

fn main() {
    let m4s = Path::new("/tmp/p151/arm/init-stream0.m4s");
    let mp4 = Path::new("/tmp/p151/arm/init-stream0-renamed.mp4");

    println!("== p151 diagnostic ==");
    let bytes = fs::read(m4s).expect("run the ffmpeg step first");
    println!(
        "byte-identical arms: {}",
        bytes == fs::read(mp4).expect("missing .mp4 control")
    );

    probe_read(m4s);
    probe_read(mp4);

    probe_write("m4s", &bytes);
    probe_write("mp4", &bytes); // positive control: same bytes, accepted format string

    let mut accepted: Vec<String> = c2pa::jumbf_io::get_supported_types();
    accepted.sort();
    println!("accepted n   : {}", accepted.len());
    println!("m4s accepted : {}", accepted.iter().any(|t| t == "m4s"));
}
