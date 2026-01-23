import { renderHook, act } from '@testing-library/react'
import { useAuth } from '../useAuth'
import { describe, it, expect } from 'vitest'

describe('useAuth', () => {
    it('should expose register function', () => {
        const { result } = renderHook(() => useAuth())
        expect(result.current.register).toBeDefined()
    })
})
