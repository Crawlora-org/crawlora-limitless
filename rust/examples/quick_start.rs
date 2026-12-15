use crawlora_limitless::{
    Client, LimitlessTournamentsParams, ModelLimitlessTournamentsResponseDoc,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .limitless
        .tournaments(LimitlessTournamentsParams {
            ..Default::default()
        })
        .await?;
    let data: ModelLimitlessTournamentsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
