require_relative "lib/crawlora/limitless/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-limitless"
  spec.version = Crawlora::Limitless::VERSION
  spec.summary = "Limitless TCG API client for Crawlora (30 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Limitless TCG API. Access trading-card catalogues, decklists, metagame data, tournament schedules, standings, and statistics. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=limitless-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-limitless", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-limitless/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
