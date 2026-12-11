# Source of truth for the formula in Eugst/homebrew-awake. The release
# workflow copies it there and adds the stable url/sha256.
class Awake < Formula
  desc "Keep your Mac awake: no cursor jiggling, no permissions, no dependencies"
  homepage "https://github.com/Eugst/awake"
  license "MIT"
  head "https://github.com/Eugst/awake.git", branch: "main"

  def install
    bin.install "awake"
  end

  test do
    assert_match "awake", shell_output("#{bin}/awake --version")
    system bin/"awake", "-q", "1s"
  end
end
