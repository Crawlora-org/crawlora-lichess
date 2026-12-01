require_relative "lib/crawlora/lichess/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-lichess"
  spec.version = Crawlora::Lichess::VERSION
  spec.summary = "Lichess API client for Crawlora (60 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Lichess API. Access puzzles, tablebases, tournaments, cloud evaluations, and public event listings. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=lichess-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-lichess", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-lichess/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
