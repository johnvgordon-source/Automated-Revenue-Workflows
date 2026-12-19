# Guest content submission and payment-gated publishing

**Portfolio project by John Gordon | Expat Choice / AI-enabled commercial strategy**

## Status
Business workflow requested and specified; demonstration is offline, deployment and payment automation not independently verified.

This public reference is a newly prepared, simplified example of the approach. It is not copied from a private production repository and does not establish a historical deployment or commercial outcome. Example records are fictional.

## Business purpose
Separate commercial guest posts from eligible community contributions without premature publishing.

## Reference architecture
```mermaid
flowchart TD
    S0["Submission"] --> S1
    S1["editorial eligibility"] --> S2
    S2["fee or community verification"] --> S3
    S3["verified payment event"] --> S4
    S4["human editorial gate"] --> S5
    S5["publish and receipt"]
```

## Workflow and practical example
Submission, editorial eligibility, fee or community verification, verified payment event, human editorial gate, publish and receipt.

Run the dependency-free Python example:
```sh
python3 demo.py
```
Evaluate a synthetic eligibility gate; never infer settlement from a redirect. The script includes basic assertions using synthetic records and has no network or account dependencies.

## Measurement
Track submission-to-payment conversion, time to publication and reconciliation exceptions.

## Next milestone
Integrate only in a test environment with signed webhook verification, persistent idempotency and access checks.

## Privacy and ownership
No credentials, customer records, private prompts, production configuration or proprietary scoring rules are included. This is public-facing portfolio documentation; no licence to private intellectual property is granted.

## Related professional work
- [Expat Choice](https://www.expatchoice.asia/)
- [Authority Hub Partnerships](https://www.expatchoice.asia/lifestyle/news/authorityhubpartnerships)

The linked public material is provided for context; this example is not evidence that the code runs on the live website.

## Explore the complete portfolio

[Explore John Gordon’s 22-project portfolio map ↗](PORTFOLIO.md)
