if (process.env.CONTEXT !== 'deploy-preview' || process.env.HEAD !== 'codex/consultant-review-portal') throw Error('Review-only deployment required');
