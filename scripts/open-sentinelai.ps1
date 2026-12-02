# Launch the sibling SENTINELAI synthetic desktop pilot.
param(
    [string]$Database
)

$application = Join-Path $PSScriptRoot '../../SENTINELAI/review_window.py'
if (-not (Test-Path -LiteralPath $application -PathType Leaf)) {
    throw 'The SENTINELAI sibling workspace or review_window.py is missing.'
}

$pilotArguments = @()
if ($Database) {
    $pilotArguments = @('--db', $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Database))
}
& py -3.12 -B $application @pilotArguments
exit $LASTEXITCODE
