// pass 148 instrument: does a BYTE-PRESERVED C2PA manifest box still validate
// after the packaging step rebuilds moov/mdat around it?
use std::path::Path;

use anyhow::Result;
use c2pa::{Builder, Reader, Settings};
use serde_json::json;

fn manifest_def() -> String {
    json!({
        "claim_generator_info": [{"name": "globant media-kb pass148", "version": "1"}],
        "assertions": [{
            "label": "c2pa.actions",
            "data": {"actions": [{
                "action": "c2pa.created",
                "digitalSourceType": "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
            }]}
        }]
    })
    .to_string()
}

fn sign(src: &str, dst: &str) -> Result<()> {
    let settings = Settings::new()
        .with_toml(include_str!("probe_settings.toml"))?
        // No outbound HTTP from this environment: the timestamp authority 403s
        // at the proxy. Sign without a timestamp token.
        .with_value("verify.remote_manifest_fetch", false)?;
    let context = c2pa::Context::new().with_settings(settings)?.into_shared();
    let mut builder = Builder::from_shared_context(&context).with_definition(manifest_def())?;
    if Path::new(dst).exists() {
        std::fs::remove_file(dst)?;
    }
    builder.sign_file(context.signer()?, src, dst)?;
    println!("SIGNED {} -> {}", src, dst);
    Ok(())
}

fn verify(path: &str) -> Result<()> {
    match Reader::default().with_file(path) {
        Ok(reader) => {
            println!("READ   {}", path);
            println!("  validation_state = {:?}", reader.validation_state());
            match reader.validation_results() {
                Some(r) => {
                    let j = serde_json::to_string(r)?;
                    println!("  results = {}", j);
                }
                None => println!("  results = <none>"),
            }
        }
        Err(e) => println!("NOREAD {} -> {}", path, e),
    }
    Ok(())
}

fn main() -> Result<()> {
    let a: Vec<String> = std::env::args().collect();
    match a.get(1).map(|s| s.as_str()) {
        Some("sign") => sign(&a[2], &a[3]),
        Some("verify") => verify(&a[2]),
        _ => {
            eprintln!("usage: carriage_probe sign <in> <out> | verify <file>");
            Ok(())
        }
    }
}
