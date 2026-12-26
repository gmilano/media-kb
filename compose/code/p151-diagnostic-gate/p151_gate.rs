// p151 instrument — media KB pass 151, nomination 1, second limb.
//
// Drives the gate a SIGNING client actually reaches (`Builder::save_to_stream` ->
// `HandlerRegistry::write_c2pa`), not the `jumbf_io` helper. Written after the first
// instrument was found to measure a public but off-path site (151-P6, defect 4).
//
// Run from its published location:
//   cargo test -p c2pa --features file_io --test p151_gate -- --nocapture
//
// Arms: the real .m4s init segment ffmpeg's DASH muxer emits, and the byte-identical .mp4
// control. No network, no signer, no timestamp authority — the upstream test that covers
// this path cannot run here because its TSA returns HTTP 403 through the session proxy.

use std::io::Cursor;

use c2pa::{settings::Settings, Builder, Context, Result};

const M4S: &str = "/tmp/p151/arm/init-stream0.m4s";

// DEFECT LOG (151-P6, defect 5): the first version of this test called
// `Builder::default()`. `save_to_stream` checks `trust.signer_info` BEFORE it reaches the
// format gate, so every arm returned "`trust.signer_info` is missing from settings" and the
// test measured the settings check, not the format check. That ordering is itself a finding:
// a client with no signer configured never learns that its format is wrong.
fn signing_context() -> Context {
    Context::new()
        .with_settings(
            Settings::new()
                .with_toml(include_str!("../tests/fixtures/test_settings.toml"))
                .expect("test_settings.toml should be valid"),
        )
        .expect("test settings should build a context")
}

#[test]
fn p151_write_gate_names_the_format_and_the_near_set() -> Result<()> {
    let bytes = std::fs::read(M4S).expect("run the ffmpeg step in README.md first");

    // ARM 1 — the rejected format string.
    let mut builder = Builder::from_context(signing_context());
    let mut src = Cursor::new(bytes.clone());
    let mut dst = Cursor::new(Vec::new());
    let rejected = builder.save_to_stream("m4s", &mut src, &mut dst);
    let msg = match &rejected {
        Err(e) => format!("{e}"),
        Ok(_) => panic!("expected a rejection for m4s, got Ok"),
    };
    println!("m4s  -> {msg}");

    // The whole point of the contribution: the message is actionable.
    assert!(msg.contains("m4s"), "message must name the rejected format: {msg}");
    assert!(
        msg.contains("m4a") || msg.contains("m4v") || msg.contains("writer"),
        "message must name an accepted neighbour or the accepted count: {msg}"
    );
    assert!(msg.len() < 400, "message must stay loggable, got {} chars", msg.len());

    // ARM 2 — positive control: byte-identical input, accepted format string.
    let mut builder = Builder::from_context(signing_context());
    let mut src = Cursor::new(bytes);
    let mut dst = Cursor::new(Vec::new());
    let accepted = builder.save_to_stream("mp4", &mut src, &mut dst);
    println!("mp4  -> {accepted:?}");
    assert!(
        !matches!(accepted, Err(c2pa::Error::UnsupportedFormat { .. })),
        "control must not be rejected by format: {accepted:?}"
    );

    Ok(())
}

#[test]
fn p151_unknown_mime_still_reports_a_count() -> Result<()> {
    // No neighbour shares the stem, so the message must fall back to the count.
    let mut builder = Builder::from_context(signing_context());
    let mut src = Cursor::new(b"not an asset".to_vec());
    let mut dst = Cursor::new(Vec::new());
    let msg = match builder.save_to_stream("application/unknown", &mut src, &mut dst) {
        Err(e) => format!("{e}"),
        Ok(_) => panic!("expected a rejection"),
    };
    println!("application/unknown -> {msg}");
    assert!(msg.contains("application/unknown"), "{msg}");
    assert!(msg.contains("writer"), "{msg}");
    Ok(())
}
